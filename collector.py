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

