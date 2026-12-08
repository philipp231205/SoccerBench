CREATE TABLE IF NOT EXISTS matches (
	id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
	api_id bigint NOT NULL,
	kickoff_time timestamptz NOT NULL,
	team_1 text NOT NULL,
	team_2 text NOT NULL
)