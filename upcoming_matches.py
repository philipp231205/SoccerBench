import os
from dotenv import load_dotenv

load_dotenv()

import requests
from datetime import date, timedelta

from app.db import get_conn
import psycopg

FOOTBALL_DATA_API_KEY = os.getenv("FOOTBALL_DATA_API_KEY")

def pull_upcoming_matches(date_from: str, date_to: str) -> list:

	headers = {"X-Auth-Token": FOOTBALL_DATA_API_KEY}

	response = requests.get(url=f"http://api.football-data.org/v4/competitions/CL/matches?dateFrom={date_from}&dateTo={date_to}", headers=headers)
	response = response.json()

	matches = []

	for match in response["matches"]:
		match_data = {
			"api_id": match["id"],
			"kickoff_time": match["utcDate"],
			"team_1": match["homeTeam"]["name"],
			"team_2": match["awayTeam"]["name"]
		}

		matches.append(match_data)

	return matches

def insert_upcoming_matches_into_database() -> None:

	# Pulls matches for the next 3 days
	matches = pull_upcoming_matches(date.today(), date.today() + timedelta(days=3))

	if (len(matches) == 0):
		return

	# Check for duplicates
	api_ids = []

	for match in matches:
		api_ids.append(match["api_id"])

	with get_conn() as conn:
		duplicates = conn.execute(
			"SELECT api_id FROM matches WHERE api_id = ANY(%s)",
			(api_ids,)
		).fetchall()

		duplicates = [row["api_id"] for row in duplicates]

	# Insert matches
	for match in matches:

		# Not inserting duplicates
		if match["api_id"] in duplicates:
			continue

		with get_conn() as conn:
			conn.execute(
				"INSERT INTO matches (api_id, kickoff_time, team_1, team_2) VALUES (%(api_id)s, %(kickoff_time)s, %(team_1)s, %(team_2)s) RETURNING *",
				{
					"api_id": match["api_id"],
					"kickoff_time": match["kickoff_time"],
					"team_1": match["team_1"],
					"team_2": match["team_2"]
				}
			)

			conn.commit()

	return

if __name__ == "__main__":
	insert_upcoming_matches_into_database()