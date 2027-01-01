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

	response = requests.get(url=f"https://api.football-data.org/v4/competitions/CL/matches?dateFrom={date_from}&dateTo={date_to}", headers=headers, timeout=10)
	response.raise_for_status()
	response = response.json()

	matches = []

	for match in response["matches"]:
		match_data = {
			"api_id": match["id"],
			"kickoff_time": match["utcDate"],
			"status": match["status"],
			"home_team": match["homeTeam"]["name"],
			"away_team": match["awayTeam"]["name"],
			"home_score": match["score"]["fullTime"]["home"],
			"away_score": match["score"]["fullTime"]["away"],
		}

		matches.append(match_data)

	return matches

def insert_upcoming_matches_into_database() -> None:

	# Pulls matches for the next 3 days
	matches = pull_upcoming_matches(date.today(), date.today() + timedelta(days=25))

	if (len(matches) == 0):
		return

	# Insert matches
	with get_conn() as conn:
		for match in matches:
				conn.execute(
					"INSERT INTO matches (api_id, kickoff_time, status, home_team, away_team, home_score, away_score) VALUES (%(api_id)s, %(kickoff_time)s, %(status)s, %(home_team)s, %(away_team)s, %(home_score)s, %(away_score)s) ON CONFLICT (api_id) DO UPDATE SET kickoff_time = EXCLUDED.kickoff_time, status = EXCLUDED.status, home_score = EXCLUDED.home_score, away_score = EXCLUDED.away_score;",
					{
						"api_id": match["api_id"],
						"kickoff_time": match["kickoff_time"],
						"status": match["status"],
						"home_team": match["home_team"],
						"away_team": match["away_team"],
						"home_score": match["home_score"],
						"away_score": match["away_score"]
					}
				)

		conn.commit()

	return

if __name__ == "__main__":
	insert_upcoming_matches_into_database()