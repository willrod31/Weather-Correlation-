import httpx
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3

SCHEDULE_URL = "https://athletics.hanover.edu/sports/baseball/schedule/2025"
DB_PATH = "hanover.db"

def scrape_schedule():
    r = httpx.get(SCHEDULE_URL)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")

    games = []
    game_containers = soup.find_all("div", class_="sidearm-schedule-game-row")
    print(f"Found {len(game_containers)} game entries.")

    for game in game_containers:
        date_tag = game.find("div", class_="sidearm-schedule-game-opponent-date")
        opponent_tag = game.find("div", class_="sidearm-schedule-game-opponent-name")
        location_tag = game.find("div", class_="sidearm-schedule-game-location")
        result_tag = game.find("div", class_="sidearm-schedule-game-result")

        date = date_tag.text.strip() if date_tag else ""
        opponent = opponent_tag.text.strip() if opponent_tag else ""
        location = location_tag.text.strip() if location_tag else ""
        result = result_tag.text.strip() if result_tag else ""

        games.append({
            "date": date,
            "opponent": opponent,
            "location": location,
            "result": result
        })

    df = pd.DataFrame(games)
    df.to_csv("hanover_games.csv", index=False)  # optional backup

    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql("games_schedule", conn, if_exists="replace", index=False)
    print("Schedule saved to SQLite table 'games_schedule'.")
    return df

if __name__ == "__main__":
    df = scrape_schedule()
    print(df.head())
