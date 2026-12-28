package routes

import (
	"compress/gzip"
	"encoding/json"
	"errors"
	"io"
	"net/http"
	"net/http/httptest"
	"os"
	"sync"
	"sync/atomic"
	"testing"

	"github.com/gin-gonic/gin"
	"gorm.io/driver/postgres"
	"gorm.io/gorm"
	"gorm.io/gorm/logger"
)

// fakeTable stands in for the plates table; bump print to mark a write.
type fakeTable struct {
	mu     sync.Mutex
	print  string
	plates []Plate
	err    error
	loads  atomic.Int32
}

func (f *fakeTable) set(print string, plates []Plate, err error) {
	f.mu.Lock()
	defer f.mu.Unlock()
	f.print, f.plates, f.err = print, plates, err
}

func (f *fakeTable) cache() *plateListCache {
	return &plateListCache{
		fingerprint: func() (string, error) {
			f.mu.Lock()
			defer f.mu.Unlock()
			return f.print, f.err
		},
		load: func() ([]Plate, error) {
			f.loads.Add(1)
			f.mu.Lock()
			defer f.mu.Unlock()
			return f.plates, nil
		},
	}
}

func plateServer(cache *plateListCache) http.Handler {
	gin.SetMode(gin.TestMode)
	router := gin.New()
	registerPlateList(router, cache)
	return router
}

func getPlates(h http.Handler, query, encoding string) *httptest.ResponseRecorder {
	req := httptest.NewRequest(http.MethodGet, "/plates"+query, nil)
	if encoding != "" {
		req.Header.Set("Accept-Encoding", encoding)
	}
	w := httptest.NewRecorder()
	h.ServeHTTP(w, req)
	return w
}

func decodePlates(t *testing.T, r io.Reader) []Plate {
	t.Helper()
	var plates []Plate
	if err := json.NewDecoder(r).Decode(&plates); err != nil {
		t.Fatal(err)
	}
	return plates
}

func samplePlates() []Plate {
	svg := `<svg viewBox="0 0 300 150"><text>A & B</text></svg>`
	category := "military"
	return []Plate{{ID: 1, State: "Ohio", SvgCode: &svg, StackOrder: 1}, {ID: 2, State: "Ohio", StackOrder: 2, Category: &category}}
}

func TestPlateListEncodings(t *testing.T) {
	table := &fakeTable{print: "a", plates: samplePlates()}
	h := plateServer(table.cache())

	zipped := getPlates(h, "", "br, gzip")
	if zipped.Code != http.StatusOK || zipped.Header().Get("Content-Encoding") != "gzip" {
		t.Fatalf("got %d %v", zipped.Code, zipped.Header())
	}
	body, err := gzip.NewReader(zipped.Body)
	if err != nil {
		t.Fatal(err)
	}
	for name, plates := range map[string][]Plate{
		"gzip":     decodePlates(t, body),
		"plain":    decodePlates(t, getPlates(h, "", "").Body),
		"declined": decodePlates(t, getPlates(h, "", "gzip;q=0").Body),
	} {
		if len(plates) != 2 || *plates[0].SvgCode != *samplePlates()[0].SvgCode || plates[1].SvgCode != nil {
			t.Errorf("%s: plates did not survive: %+v", name, plates)
		}
		if plates[0].Category != nil || plates[1].Category == nil || *plates[1].Category != "military" {
			t.Errorf("%s: categories did not survive: %+v", name, plates)
		}
	}
	if got := zipped.Header().Get("X-Total-Count"); got != "2" {
		t.Errorf("X-Total-Count = %q", got)
	}
}

func TestPlateListVersion(t *testing.T) {
	table := &fakeTable{print: "a", plates: samplePlates()}
	h := plateServer(table.cache())
	version := getPlates(h, "", "gzip").Header().Get("X-Plates-Version")
	if version == "" {
		t.Fatal("no version")
	}

	same := getPlates(h, "?version="+version, "gzip")
	if same.Code != http.StatusNoContent || same.Body.Len() != 0 {
		t.Fatalf("unchanged list: got %d with %d bytes", same.Code, same.Body.Len())
	}

	// A migration rerun rewrites rows without changing them.
	table.set("b", samplePlates(), nil)
	if w := getPlates(h, "?version="+version, "gzip"); w.Code != http.StatusNoContent {
		t.Errorf("rewritten but identical list: got %d", w.Code)
	}

	changed := samplePlates()
	changed[1].DesignName = "Redrawn"
	table.set("c", changed, nil)
	w := getPlates(h, "?version="+version, "")
	if w.Code != http.StatusOK || w.Header().Get("X-Plates-Version") == version {
		t.Fatalf("changed list: got %d, version %q", w.Code, w.Header().Get("X-Plates-Version"))
	}
	if plates := decodePlates(t, w.Body); plates[1].DesignName != "Redrawn" {
		t.Errorf("served an old list: %+v", plates)
	}
}

func TestPlateListBuildsOncePerChange(t *testing.T) {
	table := &fakeTable{print: "a", plates: samplePlates()}
	h := plateServer(table.cache())
	var wg sync.WaitGroup
	for i := 0; i < 20; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			getPlates(h, "", "gzip")
		}()
	}
	wg.Wait()
	if n := table.loads.Load(); n != 1 {
		t.Errorf("loaded the table %d times", n)
	}
}

func TestPlateListDatabaseError(t *testing.T) {
	table := &fakeTable{err: errors.New("down")}
	h := plateServer(table.cache())
	if w := getPlates(h, "", "gzip"); w.Code != http.StatusInternalServerError {
		t.Fatalf("got %d", w.Code)
	}
	table.set("a", samplePlates(), nil)
	if w := getPlates(h, "", "gzip"); w.Code != http.StatusOK {
		t.Errorf("did not recover: %d", w.Code)
	}
}

func TestPlateListEmpty(t *testing.T) {
	h := plateServer((&fakeTable{}).cache())
	if body := getPlates(h, "", "").Body.String(); body != "[]" {
		t.Errorf("got %q", body)
	}
}

// The fingerprint is plain SQL against a Postgres system column, so check it
// on a real one: it must move on an update, even with no updated_at trigger.
func TestPlateFingerprint(t *testing.T) {
	dsn := os.Getenv("TEST_DATABASE_DSN")
	if dsn == "" {
		t.Skip("TEST_DATABASE_DSN not set")
	}
	db, err := gorm.Open(postgres.Open(dsn), &gorm.Config{Logger: logger.Discard})
	if err != nil {
		t.Fatal(err)
	}
	// Rolled back at the end, so no plate in the test database changes.
	tx := db.Begin()
	defer tx.Rollback()
	// A temporary table hides the real one for this transaction.
	if err := tx.Exec(`CREATE TEMP TABLE plates (id int, state text, stack_order int) ON COMMIT DROP`).Error; err != nil {
		t.Fatal(err)
	}
	cache := newPlateListCache(tx)
	read := func() string {
		t.Helper()
		print, err := cache.fingerprint()
		if err != nil {
			t.Fatal(err)
		}
		return print
	}

	empty := read()
	// Each savepoint is its own subtransaction, as separate migrations would be.
	step := func(sql string) {
		t.Helper()
		if err := tx.Transaction(func(s *gorm.DB) error { return s.Exec(sql).Error }); err != nil {
			t.Fatal(err)
		}
	}
	step(`INSERT INTO plates VALUES (1, 'Ohio', 1), (2, 'Iowa', 1)`)
	inserted := read()
	if inserted == empty || inserted != read() {
		t.Fatalf("insert: %q then %q", empty, inserted)
	}
	step(`UPDATE plates SET state = 'Utah' WHERE id = 2`)
	if read() == inserted {
		t.Error("an update left the fingerprint unchanged")
	}
}
