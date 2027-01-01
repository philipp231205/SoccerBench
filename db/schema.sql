CREATE TABLE IF NOT EXISTS matches (
	id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
	api_id bigint NOT NULL UNIQUE,
	kickoff_time timestamptz NOT NULL,
	status text NOT NULL,
	home_team text NOT NULL,
	away_team text NOT NULL,
	home_score int,
	away_score int
)