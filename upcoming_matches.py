import os
from dotenv import load_dotenv

load_dotenv()

import requests
from datetime import date, timedelta

FOOTBALL_DATA_API_KEY = os.getenv("FOOTBALL_DATA_API_KEY")

def pull_upcoming_matches(date_from: str, date_to: str) -> list:

	headers = {"X-Auth-Token": FOOTBALL_DATA_API_KEY}

	response = requests.get(url=f"http://api.football-data.org/v4/competitions/CL/matches?dateFrom={date_from}&dateTo={date_to}", headers=headers)
	response = response.json()

	matches = []

	for match in response["matches"]:
		match_data = {
			"api_id": match["id"],
			"kick_off_time": match["utcDate"],
			"team_1": match["homeTeam"]["name"],
			"team_2": match["awayTeam"]["name"]
		}

		matches.append(match_data)

	return matches

def insert_upcoming_matches_into_database() -> None:
	return

if __name__ == "__main__":
	pull_upcoming_matches(date.today(), date.today() + timedelta(days=3))