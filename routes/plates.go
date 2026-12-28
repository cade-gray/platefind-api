package routes

import (
	"bytes"
	"compress/gzip"
	"io"
	"log"
	"net/http"
	"strconv"
	"strings"

	"github.com/gin-gonic/gin"
	"gorm.io/gorm"
)

type Plate struct {
	ID                int     `json:"id" gorm:"primaryKey"`
	State             string  `json:"state" gorm:"column:state"`
	Country           string  `json:"country" gorm:"column:country"`
	DesignName        string  `json:"design_name" gorm:"column:design_name"`
	DesignDescription string  `json:"design_description" gorm:"column:design_description"`
	DesignReasoning   string  `json:"design_reasoning" gorm:"column:design_reasoning"`
	SvgCode           *string `json:"svg_code" gorm:"column:svg_code"`
	// StackOrder places the plate in its state's stack; 1 is the standard plate on top.
	StackOrder int `json:"stack_order" gorm:"column:stack_order"`
	// PopularityRank is the plate's place in the state's latest published count,
	// or null when the state publishes no ranking.
	PopularityRank *int `json:"popularity_rank" gorm:"column:popularity_rank"`
	// InfoURL links the official page of the organization or program a specialty
	// plate supports; null for standard plates and rows not yet linked.
	InfoURL *string `json:"info_url" gorm:"column:info_url"`
	// Category says what a specialty plate is for ("military", "college" and so
	// on), so the app can group a state's plates; null for standard plates.
	Category *string `json:"category" gorm:"column:category"`
}

func RegisterPlateRoutes(router *gin.Engine, db *gorm.DB) {
	registerPlateList(router, newPlateListCache(db))
	// get plate by id
	router.GET("/plates/:id", func(c *gin.Context) {
		id := c.Param("id")
		var plate Plate
		if err := db.First(&plate, id).Error; err != nil {
			c.JSON(http.StatusNotFound, gin.H{"error": "Plate not found"})
			return
		}
		c.JSON(http.StatusOK, plate)
	})
}

// registerPlateList serves GET /plates. The app sends the version it has saved
// as ?version=, and gets an empty 204 when that is still current. It is a query
// parameter rather than If-None-Match because that header would cost a
// cross-origin preflight.
func registerPlateList(router *gin.Engine, cache *plateListCache) {
	// Build the list now so the first visitor after a deploy doesn't wait for it.
	go func() {
		if _, err := cache.get(); err != nil {
			log.Println("could not prepare the plate list:", err)
		}
	}()

	router.GET("/plates", func(c *gin.Context) {
		list, err := cache.get()
		if err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{"error": "Failed to retrieve plates"})
			return
		}
		// The app reads the count up front to show progress while it parses.
		c.Header("X-Total-Count", strconv.Itoa(list.count))
		c.Header("X-Plates-Version", list.version)
		c.Header("Access-Control-Expose-Headers", "X-Total-Count, X-Plates-Version")
		// The app keeps its own copy; a second one in the browser's cache is waste.
		c.Header("Cache-Control", "no-store")
		if c.Query("version") == list.version {
			c.Status(http.StatusNoContent)
			return
		}

		c.Writer.Header().Add("Vary", "Accept-Encoding")
		c.Header("Content-Type", "application/json; charset=utf-8")
		if acceptsGzip(c.GetHeader("Accept-Encoding")) {
			c.Header("Content-Encoding", "gzip")
			c.Header("Content-Length", strconv.Itoa(len(list.gz)))
			c.Status(http.StatusOK)
			_, _ = c.Writer.Write(list.gz)
			return
		}
		plain, err := gzip.NewReader(bytes.NewReader(list.gz))
		if err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{"error": "Failed to retrieve plates"})
			return
		}
		c.Status(http.StatusOK)
		_, _ = io.Copy(c.Writer, plain)
	})
}

// acceptsGzip reads an Accept-Encoding header, honouring "gzip;q=0".
func acceptsGzip(header string) bool {
	for _, part := range strings.Split(header, ",") {
		name, params, _ := strings.Cut(part, ";")
		if !strings.EqualFold(strings.TrimSpace(name), "gzip") {
			continue
		}
		q, found := strings.CutPrefix(strings.ReplaceAll(params, " ", ""), "q=")
		if !found {
			return true
		}
		weight, err := strconv.ParseFloat(q, 64)
		return err == nil && weight > 0
	}
	return false
}
