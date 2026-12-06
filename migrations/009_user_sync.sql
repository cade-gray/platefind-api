-- Cloud sync of each signed-in player's trips and Plate Passport (POST /sync).
-- user_id is auth_db's users.idusers, as returned by the auth API's GET /me;
-- platefind_db holds no accounts of its own.
--
-- Every stored change takes the next sync_seq value; a device's sync cursor is
-- the highest seq it has seen. Rows are never deleted: a removal is stored as
-- deleted = true, so it reaches the player's other devices too.

CREATE SEQUENCE IF NOT EXISTS sync_seq;

CREATE TABLE IF NOT EXISTS user_trips (
  user_id    BIGINT       NOT NULL,
  id         VARCHAR(64)  NOT NULL,  -- the app's own trip id (a UUID)
  name       VARCHAR(200) NOT NULL,
  started_at BIGINT       NOT NULL,  -- ms since epoch, as the app stores it
  ended_at   BIGINT,                 -- null while the trip is running
  updated_at BIGINT       NOT NULL,  -- device clock when it last changed; newer wins
  deleted    BOOLEAN      NOT NULL DEFAULT FALSE,
  seq        BIGINT       NOT NULL DEFAULT nextval('sync_seq'),
  PRIMARY KEY (user_id, id)
);

CREATE TABLE IF NOT EXISTS user_sightings (
  user_id    BIGINT      NOT NULL,
  plate_id   INTEGER     NOT NULL,
  trip_id    VARCHAR(64) NOT NULL DEFAULT '',  -- '' = logged with no trip running
  at         BIGINT      NOT NULL,
  updated_at BIGINT      NOT NULL,
  deleted    BOOLEAN     NOT NULL DEFAULT FALSE,
  seq        BIGINT      NOT NULL DEFAULT nextval('sync_seq'),
  PRIMARY KEY (user_id, plate_id, trip_id)
);

CREATE INDEX IF NOT EXISTS user_trips_user_seq ON user_trips (user_id, seq);
CREATE INDEX IF NOT EXISTS user_sightings_user_seq ON user_sightings (user_id, seq);

GRANT SELECT, INSERT, UPDATE, DELETE ON user_trips, user_sightings TO gorm;
GRANT USAGE, SELECT ON SEQUENCE sync_seq TO gorm;
