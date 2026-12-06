// Package auth checks the bearer tokens PlateFind gets from the cadegray.dev
// sign-in (login.cadegray.dev, backed by admin-site-api's auth_db).
//
// platefind-api holds no passwords or sessions of its own. It asks the auth
// API who a token belongs to (GET /me) and caches the answer briefly, so a
// burst of syncs costs one lookup. Signing out deletes the token there, which
// this service notices within CacheTTL.
package auth

import (
	"context"
	"crypto/sha256"
	"encoding/json"
	"errors"
	"net/http"
	"strings"
	"sync"
	"time"

	"github.com/gin-gonic/gin"
)

// CacheTTL bounds how long a signed-out token keeps working here.
const CacheTTL = 5 * time.Minute

// User is who a token belongs to. ID is auth_db's users.idusers, the stable
// key PlateFind data is stored under.
type User struct {
	ID       int64  `json:"id"`
	Username string `json:"username"`
}

var ErrInvalidToken = errors.New("invalid token")

type cached struct {
	user    User
	expires time.Time
}

// Verifier resolves tokens against the auth API.
type Verifier struct {
	baseURL string
	client  *http.Client
	now     func() time.Time

	mu    sync.Mutex
	cache map[[32]byte]cached
}

func NewVerifier(baseURL string) *Verifier {
	return &Verifier{
		baseURL: strings.TrimRight(baseURL, "/"),
		client:  &http.Client{Timeout: 5 * time.Second},
		now:     time.Now,
		cache:   map[[32]byte]cached{},
	}
}

// Verify returns the token's user, or ErrInvalidToken when the auth API
// rejects it. Any other error means the auth API could not be asked.
func (v *Verifier) Verify(ctx context.Context, token string) (User, error) {
	// Keyed by hash so the cache never holds the token itself.
	key := sha256.Sum256([]byte(token))
	now := v.now()

	v.mu.Lock()
	if hit, ok := v.cache[key]; ok && now.Before(hit.expires) {
		v.mu.Unlock()
		return hit.user, nil
	}
	v.mu.Unlock()

	req, err := http.NewRequestWithContext(ctx, http.MethodGet, v.baseURL+"/me", nil)
	if err != nil {
		return User{}, err
	}
	req.Header.Set("Authorization", "Bearer "+token)
	resp, err := v.client.Do(req)
	if err != nil {
		return User{}, err
	}
	defer resp.Body.Close()

	switch {
	case resp.StatusCode == http.StatusUnauthorized || resp.StatusCode == http.StatusBadRequest:
		return User{}, ErrInvalidToken
	case resp.StatusCode != http.StatusOK:
		return User{}, errors.New("auth API returned " + resp.Status)
	}

	var user User
	if err := json.NewDecoder(resp.Body).Decode(&user); err != nil {
		return User{}, err
	}
	if user.ID <= 0 {
		return User{}, errors.New("auth API returned no user id")
	}

	v.mu.Lock()
	// Drop expired entries now and then so the map cannot grow forever.
	if len(v.cache) > 1000 {
		for k, c := range v.cache {
			if now.After(c.expires) {
				delete(v.cache, k)
			}
		}
	}
	v.cache[key] = cached{user: user, expires: now.Add(CacheTTL)}
	v.mu.Unlock()
	return user, nil
}

// Required rejects requests without a valid bearer token and puts the User on
// the context under "user".
func (v *Verifier) Required() gin.HandlerFunc {
	return func(c *gin.Context) {
		header := c.GetHeader("Authorization")
		token, ok := strings.CutPrefix(header, "Bearer ")
		if !ok || token == "" {
			c.AbortWithStatusJSON(http.StatusUnauthorized, gin.H{"error": "Sign in required"})
			return
		}

		user, err := v.Verify(c.Request.Context(), token)
		if errors.Is(err, ErrInvalidToken) {
			c.AbortWithStatusJSON(http.StatusUnauthorized, gin.H{"error": "Session expired. Sign in again."})
			return
		}
		if err != nil {
			c.AbortWithStatusJSON(http.StatusServiceUnavailable, gin.H{"error": "Sign-in service unavailable"})
			return
		}
		c.Set("user", user)
		c.Next()
	}
}

// FromContext returns the user Required stored.
func FromContext(c *gin.Context) User {
	user, _ := c.Get("user")
	u, _ := user.(User)
	return u
}
