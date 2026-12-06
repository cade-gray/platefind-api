package main

import (
	"fmt"
	"log"
	"net/http"
	"os"

	"platefind-api/auth"
	"platefind-api/routes"

	"github.com/gin-gonic/gin"
	"gorm.io/driver/postgres"
	"gorm.io/gorm"
)

func main() {
	router := gin.Default()
	host := os.Getenv("DB_HOST")
	user := os.Getenv("DB_USER")
	password := os.Getenv("DB_PASSWORD")
	dbname := os.Getenv("DB_NAME")
	port := os.Getenv("DB_PORT")
	sslmode := os.Getenv("DB_SSLMODE")

	dsn := fmt.Sprintf(
		"host=%s user=%s password=%s dbname=%s port=%s sslmode=%s",
		host, user, password, dbname, port, sslmode,
	)
	db, err := gorm.Open(postgres.Open(dsn), &gorm.Config{})
	if err != nil {
		panic("failed to connect database")
	}

	// Empty CORS_ORIGINS keeps today's setup, where Caddy adds the header.
	router.Use(auth.CORS(os.Getenv("CORS_ORIGINS")))

	routes.RegisterPlateRoutes(router, db)

	// Sign-in lives at login.cadegray.dev; this API only checks the tokens it
	// hands out, against the auth API (admin-site-api) named here.
	if authURL := os.Getenv("AUTH_API_URL"); authURL != "" {
		routes.RegisterSyncRoutes(router, db, auth.NewVerifier(authURL))
	} else {
		log.Println("AUTH_API_URL is not set, so POST /sync is off")
	}

	router.GET("/health", func(c *gin.Context) {
		c.JSON(http.StatusOK, gin.H{"status": "ok"})
	})
	listenPort := os.Getenv("PORT")
	if listenPort == "" {
		listenPort = "4269"
	}
	router.Run(":" + listenPort)
}
