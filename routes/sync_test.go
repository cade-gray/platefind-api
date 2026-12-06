package routes

import (
	"bytes"
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"testing"

	"platefind-api/auth"

	"github.com/gin-gonic/gin"
	"gorm.io/driver/postgres"
	"gorm.io/gorm"
	"gorm.io/gorm/logger"
)

// newSyncServer wires /sync to TEST_DATABASE_DSN (a database with
// migrations/009_user_sync.sql applied) and a fake auth API that knows two
// tokens. It skips without a database.
func newSyncServer(t *testing.T) http.Handler {
	dsn := os.Getenv("TEST_DATABASE_DSN")
	if dsn == "" {
		t.Skip("TEST_DATABASE_DSN not set")
	}
	db, err := gorm.Open(postgres.Open(dsn), &gorm.Config{Logger: logger.Discard})
	if err != nil {
		t.Fatal(err)
	}
	clean := func() {
		db.Exec("DELETE FROM user_trips WHERE user_id IN (9001, 9002)")
		db.Exec("DELETE FROM user_sightings WHERE user_id IN (9001, 9002)")
	}
	clean()
	t.Cleanup(clean)

	authAPI := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		switch r.Header.Get("Authorization") {
		case "Bearer alice":
			json.NewEncoder(w).Encode(map[string]any{"id": 9001, "username": "alice"})
		case "Bearer bob":
			json.NewEncoder(w).Encode(map[string]any{"id": 9002, "username": "bob"})
		default:
			w.WriteHeader(http.StatusUnauthorized)
		}
	}))
	t.Cleanup(authAPI.Close)

	gin.SetMode(gin.TestMode)
	router := gin.New()
	RegisterSyncRoutes(router, db, auth.NewVerifier(authAPI.URL))
	return router
}

func doSync(t *testing.T, h http.Handler, token string, req syncRequest) (int, syncResponse) {
	t.Helper()
	body, _ := json.Marshal(req)
	r := httptest.NewRequest(http.MethodPost, "/sync", bytes.NewReader(body))
	r.Header.Set("Content-Type", "application/json")
	if token != "" {
		r.Header.Set("Authorization", "Bearer "+token)
	}
	w := httptest.NewRecorder()
	h.ServeHTTP(w, r)
	var resp syncResponse
	json.Unmarshal(w.Body.Bytes(), &resp)
	return w.Code, resp
}

func ptr[T any](v T) *T { return &v }

func TestSyncNeedsAValidToken(t *testing.T) {
	h := newSyncServer(t)
	if code, _ := doSync(t, h, "", syncRequest{}); code != http.StatusUnauthorized {
		t.Fatalf("no token: %d", code)
	}
	if code, _ := doSync(t, h, "mallory", syncRequest{}); code != http.StatusUnauthorized {
		t.Fatalf("bad token: %d", code)
	}
}

func TestSyncAcrossTwoDevices(t *testing.T) {
	h := newSyncServer(t)

	// Phone: first sign-in uploads its trip and two sightings.
	code, phone := doSync(t, h, "alice", syncRequest{
		Trips: []SyncTrip{{ID: "t1", Name: "Beach", StartedAt: 100, UpdatedAt: 100}},
		Sightings: []SyncSighting{
			{PlateID: 1, TripID: ptr("t1"), At: 110, UpdatedAt: 110},
			{PlateID: 2, At: 50, UpdatedAt: 50},
		},
	})
	if code != http.StatusOK || len(phone.Trips) != 1 || len(phone.Sightings) != 2 || phone.Cursor == 0 {
		t.Fatalf("phone first sync: %d %+v", code, phone)
	}

	// Laptop: first sign-in with its own sighting gets the phone's data merged in.
	_, laptop := doSync(t, h, "alice", syncRequest{
		Sightings: []SyncSighting{{PlateID: 3, At: 70, UpdatedAt: 70}},
	})
	if len(laptop.Trips) != 1 || len(laptop.Sightings) != 3 {
		t.Fatalf("laptop first sync: %+v", laptop)
	}

	// Bob sees none of it.
	if _, bob := doSync(t, h, "bob", syncRequest{}); len(bob.Trips)+len(bob.Sightings) != 0 {
		t.Fatalf("bob sees alice's data: %+v", bob)
	}

	// Laptop un-logs plate 1 and renames the trip.
	_, laptop2 := doSync(t, h, "alice", syncRequest{
		Cursor:    laptop.Cursor,
		Trips:     []SyncTrip{{ID: "t1", Name: "Beach week", StartedAt: 100, UpdatedAt: 300}},
		Sightings: []SyncSighting{{PlateID: 1, TripID: ptr("t1"), At: 110, UpdatedAt: 300, Deleted: true}},
	})

	// Phone, offline, renamed the trip earlier (200 < 300): its change loses,
	// and its pull carries the laptop's rename and removal.
	_, phone2 := doSync(t, h, "alice", syncRequest{
		Cursor: phone.Cursor,
		Trips:  []SyncTrip{{ID: "t1", Name: "Old name", StartedAt: 100, UpdatedAt: 200}},
	})
	if len(phone2.Trips) != 1 || phone2.Trips[0].Name != "Beach week" {
		t.Fatalf("phone should get the newer rename: %+v", phone2.Trips)
	}
	var removed bool
	for _, s := range phone2.Sightings {
		if s.PlateID == 1 && s.Deleted {
			removed = true
		}
		if s.PlateID == 3 && s.TripID != nil {
			t.Fatalf("no-trip sighting came back with a trip: %+v", s)
		}
	}
	if !removed {
		t.Fatalf("phone should get the removal of plate 1: %+v", phone2.Sightings)
	}

	// Nothing new since the laptop's last cursor except what the phone pushed
	// (which lost, so changed nothing).
	_, laptop3 := doSync(t, h, "alice", syncRequest{Cursor: laptop2.Cursor})
	if len(laptop3.Trips)+len(laptop3.Sightings) != 0 {
		t.Fatalf("a losing push should not show up as a change: %+v", laptop3)
	}
}

func TestSyncRejectsBadRecords(t *testing.T) {
	h := newSyncServer(t)
	cases := []syncRequest{
		{Trips: []SyncTrip{{ID: "", Name: "x", UpdatedAt: 1}}},
		{Trips: []SyncTrip{{ID: "t", Name: "x"}}},
		{Sightings: []SyncSighting{{PlateID: 0, UpdatedAt: 1}}},
		{Sightings: []SyncSighting{{PlateID: 1, TripID: ptr(""), UpdatedAt: 1}}},
	}
	for i, req := range cases {
		if code, _ := doSync(t, h, "alice", req); code != http.StatusBadRequest {
			t.Errorf("case %d: %d, want 400", i, code)
		}
	}
}
