# Bring in Python's date/time, JSON, file tools, imports the fixed get_weather function.
from datetime import datetime, timezone
import json
import os
from weather import get_weather

# Global constants placed at the top of the file so that no magic numbers are within functions below.
DEFAULT_LOG_FILE "weather_log.json"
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
        fetched_at = datetimenow(timezone.utc).isoformat()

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
        existin.append(record)

    #Write the full list back to disk.
    with open(log_path, "w") as f:
        json.dump(existing, f, indent=2)


