# Bring in Python's date/time, JSON, file tools, imports the fixed get_weather function.
from datetime import datetime, timezone
import json
import os
from weather import get_weather

# Global constants placed at the top of the file so that no magic numbers are within functions below
DEFAULT_LOG_FILE = "weather_log.json"
TEMP_DECIMAL_PLACES = 2

def fetch_all_cities(cities):
    """Fetch current weather for each city in `cities`.
    Inputs:
        `cities`: list of dicts, each with 'name', 'lat' and 'lon'.
    Outputs:
        `list of dicts with keys 'city', 'fetched_at', and 'weather'.
    """
    results = []
    # Process each city inside the loop so that every city is recorded.
    for city in cities:
        name = city.get("name", "Unknown")
        lat =  city.get("lat")
        lon =  city.get ("lon")
        fetched_at = datetime.now(timezone.utc).isoformat()

        # Check for missing coordinates before calling get_weather().
        if lat is None or lon is None:
            results.append({
                "city": name,
                "fetched_at": fetched_at,
                "weather": None
            })
            continue

        weather_data = get_weather(lat, lon)
        results.append({
                "city": name,
                "fetched_at": fetched_at,
                "weather": weather_data
            })
    return results 

def update_log(log_path, new_results):
    """Append `new_results` to the JSON array stored at `log_path`.

    Inputs:
        `log_path`: string path to the JSON log file.
        `new_results`: list of dicts returned by `fetch_all_cities`.
    Outputs: 
        `None. Updates `log_path` directly on disk.
    """
    existing = []

    # Load existing records only if the log file already exists.
    if os.path.exists(log_path):
        with open(log_path, "r") as f:
            raw_content = f.read().strip()
            if raw_content:
                existing = json.loads(raw_content)

    # Append each new result so that previous runs are preserved.
    for record in new_results:
        existing.append(record)

    # Write the full list back to disk.
    with open(log_path, "w") as f:
        json.dump(existing, f, indent=2)

def summarise_log(log_path):
    """Read `log_path` and return summary statistics as a dictionary.

    Inputs: `log_path`: string path to the JSON log file.
    Outputs:
        dict with 'total_records', 'cities_tracked', 'latest_fetch'. and avg_temperature' (rounded to 2 decimal places).
    """

    # Check for missing log file.
    if not os.path.exists(log_path):
        return {
            "total_records": 0,
            "cities_tracked": [],
            "latest_fetch": None,
            "avg_temperature": None
        }
    with open(log_path, "r") as f:
        raw_content = f.read().strip()
        records = json.loads(raw_content) if raw_content else []

    # Check for empty log list.
    if not records:
        return {
            "total_records": 0,
            "cities_tracked": [],
            "latest_fetch": None,
            "avg_temperature": None           
        }

    cities = set()
    temp_total = 0.0
    temp_count = 0
    latest_fetch = None

    # Accumulate totals, track unique cities, track latest timestamp.
    for rec in records:
        city = rec.get("city")
        if city is not None:
            cities.add(city)
        
        fetched = rec.get("fetched_at")
        if fetched is not None:
            if latest_fetch is None or fetched > latest_fetch:
                latest_fetch = fetched

        weather = rec.get("weather")
        temp = weather.get("temperature") if isinstance(weather,dict) else None
        if isinstance(temp, (int, float)):
            temp_total += temp
            temp_count += 1
    
    avg_temperature = round(temp_total / temp_count, TEMP_DECIMAL_PLACES) if temp_count > 0 else None

    return {
            "total_records": len(records),
            "cities_tracked": sorted(cities),
            "latest_fetch": latest_fetch,
            "avg_temperature": avg_temperature
            }

if __name__ == "__main__":
    cities = [
        {"name": "Sydney",    "lat": -33.87, "lon": 151.21},
        {"name": "Melbourne", "lat": -37.81, "lon": 144.96},
    ]
    results = fetch_all_cities(cities)
    print(json.dumps(results, indent=2))
    update_log(DEFAULT_LOG_FILE, results)
    print(json.dumps(summarise_log(DEFAULT_LOG_FILE), indent=2))
