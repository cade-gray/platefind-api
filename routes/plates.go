package routes

import (
	"net/http"
	"strconv"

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
}

func RegisterPlateRoutes(router *gin.Engine, db *gorm.DB) {
	// get all plates
	router.GET("/plates", func(c *gin.Context) {
		var plates []Plate
		if err := db.Order("country, state, stack_order, id").Find(&plates).Error; err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{"error": "Failed to retrieve plates"})
			return
		}
		// The list is several megabytes and streams without a length, so the app
		// reads the count up front to show a progress bar while it parses.
		c.Header("X-Total-Count", strconv.Itoa(len(plates)))
		c.Header("Access-Control-Expose-Headers", "X-Total-Count")
		c.JSON(http.StatusOK, plates)
	})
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
