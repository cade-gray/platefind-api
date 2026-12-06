package routes

import (
	"net/http"

	"platefind-api/auth"

	"github.com/gin-gonic/gin"
	"gorm.io/gorm"
	"gorm.io/gorm/clause"
)

// Sync keeps a signed-in player's trips and passport the same on every device.
//
// The app stays offline-first: localStorage is its working copy, and it calls
// POST /sync whenever it has changes or comes back online. Each call pushes
// the records changed on the device since its last sync and pulls everything
// changed on the server since the cursor it last got.
//
// Every record carries updated_at (ms, the device's clock when it changed)
// and a deleted flag, so a removal syncs like any other change. A push only
// replaces a stored row if it is newer: last write wins, per record. Every
// stored change takes the next value of sync_seq, and the cursor is the
// highest seq the device has seen.

// maxRecords caps one push. A full passport is a few thousand sightings.
const maxRecords = 20000

type SyncTrip struct {
	ID        string `json:"id" gorm:"column:id"`
	Name      string `json:"name" gorm:"column:name"`
	StartedAt int64  `json:"started_at" gorm:"column:started_at"`
	EndedAt   *int64 `json:"ended_at" gorm:"column:ended_at"`
	UpdatedAt int64  `json:"updated_at" gorm:"column:updated_at"`
	Deleted   bool   `json:"deleted" gorm:"column:deleted"`
}

type SyncSighting struct {
	PlateID int `json:"plate_id" gorm:"column:plate_id"`
	// TripID is null for a sighting logged with no trip running. It is stored
	// as "" so it can be part of the primary key.
	TripID    *string `json:"trip_id" gorm:"-"`
	At        int64   `json:"at" gorm:"column:at"`
	UpdatedAt int64   `json:"updated_at" gorm:"column:updated_at"`
	Deleted   bool    `json:"deleted" gorm:"column:deleted"`
}

type tripRow struct {
	UserID int64 `gorm:"column:user_id"`
	SyncTrip
	Seq int64 `gorm:"column:seq;->"`
}

func (tripRow) TableName() string { return "user_trips" }

type sightingRow struct {
	UserID  int64  `gorm:"column:user_id"`
	TripKey string `gorm:"column:trip_id"`
	SyncSighting
	Seq int64 `gorm:"column:seq;->"`
}

func (sightingRow) TableName() string { return "user_sightings" }

type syncRequest struct {
	Cursor    int64          `json:"cursor"`
	Trips     []SyncTrip     `json:"trips"`
	Sightings []SyncSighting `json:"sightings"`
}

type syncResponse struct {
	Cursor    int64          `json:"cursor"`
	Trips     []SyncTrip     `json:"trips"`
	Sightings []SyncSighting `json:"sightings"`
}

func validTrip(t SyncTrip) bool {
	return t.ID != "" && len(t.ID) <= 64 && len(t.Name) <= 200 && t.UpdatedAt > 0
}

func validSighting(s SyncSighting) bool {
	return s.PlateID > 0 && (s.TripID == nil || (*s.TripID != "" && len(*s.TripID) <= 64)) && s.UpdatedAt > 0
}

func tripKey(id *string) string {
	if id == nil {
		return ""
	}
	return *id
}

func RegisterSyncRoutes(router *gin.Engine, db *gorm.DB, verifier *auth.Verifier) {
	router.POST("/sync", verifier.Required(), func(c *gin.Context) {
		c.Request.Body = http.MaxBytesReader(c.Writer, c.Request.Body, 8<<20)
		var req syncRequest
		if err := c.ShouldBindJSON(&req); err != nil {
			c.JSON(http.StatusBadRequest, gin.H{"error": "Invalid sync body"})
			return
		}
		if len(req.Trips) > maxRecords || len(req.Sightings) > maxRecords {
			c.JSON(http.StatusRequestEntityTooLarge, gin.H{"error": "Too many records in one sync"})
			return
		}
		for _, t := range req.Trips {
			if !validTrip(t) {
				c.JSON(http.StatusBadRequest, gin.H{"error": "Invalid trip"})
				return
			}
		}
		for _, s := range req.Sightings {
			if !validSighting(s) {
				c.JSON(http.StatusBadRequest, gin.H{"error": "Invalid sighting"})
				return
			}
		}

		user := auth.FromContext(c)
		var resp syncResponse
		err := db.Transaction(func(tx *gorm.DB) error {
			// One sync per user at a time, so a cursor never skips past a
			// change another of their devices is still committing.
			if err := tx.Exec("SELECT pg_advisory_xact_lock(?)", user.ID).Error; err != nil {
				return err
			}
			if err := pushTrips(tx, user.ID, req.Trips); err != nil {
				return err
			}
			if err := pushSightings(tx, user.ID, req.Sightings); err != nil {
				return err
			}
			var err error
			resp, err = pull(tx, user.ID, req)
			return err
		})
		if err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{"error": "Sync failed"})
			return
		}
		c.JSON(http.StatusOK, resp)
	})
}

// newerOnly makes an upsert keep the stored row when it is at least as new.
func newerOnly(table string, columns ...string) clause.OnConflict {
	set := clause.AssignmentColumns(columns)
	set = append(set, clause.Assignment{Column: clause.Column{Name: "seq"}, Value: gorm.Expr("nextval('sync_seq')")})
	return clause.OnConflict{
		DoUpdates: set,
		Where:     clause.Where{Exprs: []clause.Expression{gorm.Expr(table + ".updated_at < excluded.updated_at")}},
	}
}

func pushTrips(tx *gorm.DB, userID int64, trips []SyncTrip) error {
	if len(trips) == 0 {
		return nil
	}
	rows := make([]tripRow, len(trips))
	for i, t := range trips {
		rows[i] = tripRow{UserID: userID, SyncTrip: t}
	}
	conflict := newerOnly("user_trips", "name", "started_at", "ended_at", "updated_at", "deleted")
	conflict.Columns = []clause.Column{{Name: "user_id"}, {Name: "id"}}
	return tx.Clauses(conflict).CreateInBatches(rows, 500).Error
}

func pushSightings(tx *gorm.DB, userID int64, sightings []SyncSighting) error {
	if len(sightings) == 0 {
		return nil
	}
	rows := make([]sightingRow, len(sightings))
	for i, s := range sightings {
		rows[i] = sightingRow{UserID: userID, TripKey: tripKey(s.TripID), SyncSighting: s}
	}
	conflict := newerOnly("user_sightings", "at", "updated_at", "deleted")
	conflict.Columns = []clause.Column{{Name: "user_id"}, {Name: "plate_id"}, {Name: "trip_id"}}
	return tx.Clauses(conflict).CreateInBatches(rows, 500).Error
}

// pull returns every row changed since the cursor, plus the stored row for
// every key just pushed. The second part matters when a push lost to a newer
// row whose seq the device has already passed: without it the device would
// keep its stale copy forever.
func pull(tx *gorm.DB, userID int64, req syncRequest) (syncResponse, error) {
	resp := syncResponse{Cursor: req.Cursor, Trips: []SyncTrip{}, Sightings: []SyncSighting{}}

	tripIDs := make([]string, len(req.Trips))
	for i, t := range req.Trips {
		tripIDs[i] = t.ID
	}
	var trips []tripRow
	q := tx.Where("user_id = ? AND seq > ?", userID, req.Cursor)
	if len(tripIDs) > 0 {
		q = tx.Where("user_id = ? AND (seq > ? OR id IN ?)", userID, req.Cursor, tripIDs)
	}
	if err := q.Order("seq").Find(&trips).Error; err != nil {
		return resp, err
	}

	var sightings []sightingRow
	if err := tx.Where("user_id = ? AND seq > ?", userID, req.Cursor).Order("seq").Find(&sightings).Error; err != nil {
		return resp, err
	}
	seen := map[[2]any]bool{}
	for _, s := range sightings {
		seen[[2]any{s.PlateID, s.TripKey}] = true
	}
	// Pushed sightings not already in the list, fetched by their keys.
	for start := 0; start < len(req.Sightings); start += 500 {
		end := min(start+500, len(req.Sightings))
		var pairs [][]any
		for _, s := range req.Sightings[start:end] {
			if !seen[[2]any{s.PlateID, tripKey(s.TripID)}] {
				pairs = append(pairs, []any{s.PlateID, tripKey(s.TripID)})
			}
		}
		if len(pairs) == 0 {
			continue
		}
		var extra []sightingRow
		if err := tx.Where("user_id = ? AND (plate_id, trip_id) IN ?", userID, pairs).Find(&extra).Error; err != nil {
			return resp, err
		}
		sightings = append(sightings, extra...)
	}

	for _, t := range trips {
		resp.Trips = append(resp.Trips, t.SyncTrip)
		resp.Cursor = max(resp.Cursor, t.Seq)
	}
	for _, s := range sightings {
		out := s.SyncSighting
		if s.TripKey != "" {
			id := s.TripKey
			out.TripID = &id
		}
		resp.Sightings = append(resp.Sightings, out)
		resp.Cursor = max(resp.Cursor, s.Seq)
	}
	return resp, nil
}
