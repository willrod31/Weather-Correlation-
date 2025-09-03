import pandas as pd
import httpx
import time
import re
import sqlite3
from datetime import datetime, timedelta

API_KEY = "2e7358360cbc49828d5135548250309"
BASE_URL = "http://api.weatherapi.com/v1/history.json"
DB_PATH = "hanover.db"
MAX_DAYS_BACK = 365

def parse_messy_date(raw_date_str):
    try:
        match = re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{1,2}", raw_date_str)
        if not match:
            return None
        date_part = match.group(0)
        full_date_str = f"{date_part} 2025"
        return datetime.strptime(full_date_str, "%b %d %Y")
    except Exception as e:
        print(f"Failed to parse date: {raw_date_str} -> {e}")
        return None

def get_weather(city, date):
    params = {
        "key": API_KEY,
        "q": city,
        "dt": date
    }
    try:
        r = httpx.get(BASE_URL, params=params)
        r.raise_for_status()
        data = r.json()
        if "forecast" in data and data["forecast"]["forecastday"]:
            forecast = data["forecast"]["forecastday"][0]["day"]
            return {
                "avgtemp_f": forecast.get("avgtemp_f"),
                "condition": forecast.get("condition", {}).get("text")
            }
        else:
            raise ValueError("Missing 'forecast' in response")
    except httpx.HTTPStatusError as e:
        print(f"HTTP error on {date}: {e}")
        return {"avgtemp_f": None, "condition": None}
    except Exception as e:
        print(f"Failed on {date}: {e}")
        return {"avgtemp_f": None, "condition": None}

def update_weather_in_db(city="Hanover, IN"):
    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql("SELECT rowid, * FROM games_schedule", conn)

        weather_cache = {}
        avgtemp_f_list = []
        condition_list = []

        for i, row in df.iterrows():
            raw_date_str = row['date']
            date_obj = parse_messy_date(raw_date_str)
            if not date_obj:
                print(f"Invalid date format: {raw_date_str}")
                avgtemp_f_list.append(None)
                condition_list.append(None)
                continue

            if date_obj < datetime.today() - timedelta(days=MAX_DAYS_BACK):
                print(f"Skipping {date_obj.date()}: too old for allowed history")
                avgtemp_f_list.append(None)
                condition_list.append(None)
                continue

            date_str = date_obj.strftime("%Y-%m-%d")

            if date_str in weather_cache:
                weather = weather_cache[date_str]
            else:
                print(f"Fetching weather for {date_str} ({i+1}/{len(df)})")
                weather = get_weather(city, date_str)
                weather_cache[date_str] = weather
                time.sleep(1)  # respect API rate limits

            avgtemp_f_list.append(weather["avgtemp_f"])
            condition_list.append(weather["condition"])

        df['avgtemp_f'] = avgtemp_f_list
        df['condition'] = condition_list

        # Remove old table and overwrite with updated data including weather
        df.drop(columns=['rowid'], inplace=True)
        df.to_sql("games_schedule", conn, if_exists="replace", index=False)
        print("Weather data updated in SQLite 'games_schedule' table.")
        return df

if __name__ == "__main__":
    df = update_weather_in_db()
    print(df.head())
