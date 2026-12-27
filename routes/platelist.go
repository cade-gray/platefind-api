package routes

import (
	"bytes"
	"compress/gzip"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"io"
	"sync"

	"gorm.io/gorm"
)

// plateList is the whole GET /plates body, compressed once and reused.
type plateList struct {
	version string // hash of the JSON, so it changes only when a plate does
	count   int
	gz      []byte
}

// plateListCache keeps the compressed list in memory between requests.
//
// Migrations are run against the database directly, so nothing tells this
// process when a plate changes. Each request therefore asks Postgres for a
// fingerprint of the table, which reads no artwork, and the list is rebuilt
// only when that differs.
type plateListCache struct {
	fingerprint func() (string, error)
	load        func() ([]Plate, error)

	mu   sync.Mutex // held while building, so a burst of requests builds once
	seen string
	list *plateList
}

func newPlateListCache(db *gorm.DB) *plateListCache {
	return &plateListCache{
		// xmin is the transaction that last wrote the row. Unlike updated_at it
		// needs no trigger, so no edit can slip past it.
		fingerprint: func() (string, error) {
			var print string
			err := db.Raw(`SELECT coalesce(md5(string_agg(id::text || ':' || xmin::text, ',' ORDER BY id)), '') FROM plates`).
				Scan(&print).Error
			return print, err
		},
		load: func() ([]Plate, error) {
			var plates []Plate
			err := db.Order("country, state, stack_order, id").Find(&plates).Error
			return plates, err
		},
	}
}

func (c *plateListCache) get() (*plateList, error) {
	c.mu.Lock()
	defer c.mu.Unlock()

	// Taken before the rows are read: a write in between leaves an old
	// fingerprint behind, and the next request rebuilds.
	print, err := c.fingerprint()
	if err != nil {
		return nil, err
	}
	if c.list != nil && c.seen == print {
		return c.list, nil
	}
	plates, err := c.load()
	if err != nil {
		return nil, err
	}
	list, err := buildPlateList(plates)
	if err != nil {
		return nil, err
	}
	c.seen, c.list = print, list
	return list, nil
}

// buildPlateList writes the plates as a JSON array straight into gzip, so the
// uncompressed list (tens of megabytes) is never held in memory as well.
func buildPlateList(plates []Plate) (*plateList, error) {
	var buf bytes.Buffer
	zip := gzip.NewWriter(&buf)
	hash := sha256.New()
	out := io.MultiWriter(zip, hash)

	enc := json.NewEncoder(out)
	// Artwork is full of < and >, which would otherwise take six bytes each.
	enc.SetEscapeHTML(false)

	if _, err := io.WriteString(out, "["); err != nil {
		return nil, err
	}
	for i := range plates {
		if i > 0 {
			if _, err := io.WriteString(out, ","); err != nil {
				return nil, err
			}
		}
		if err := enc.Encode(&plates[i]); err != nil {
			return nil, err
		}
	}
	if _, err := io.WriteString(out, "]"); err != nil {
		return nil, err
	}
	if err := zip.Close(); err != nil {
		return nil, err
	}
	return &plateList{
		version: hex.EncodeToString(hash.Sum(nil)[:8]),
		count:   len(plates),
		gz:      buf.Bytes(),
	}, nil
}
