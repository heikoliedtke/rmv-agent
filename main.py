import requests
import json

# IMPORTANT: You need to get your own accessId from the RMV API website.
# Replace "YOUR_ACCESS_ID" with your actual accessId.

BASE_URL = "https://www.rmv.de/hapi"


def get_departureboard(id):
   """
   Get the departureboard for a given id
   write some boilerplate
   """
   if ACCESS_ID == "YOUR_ACCESS_ID":
        return "Please replace 'YOUR_ACCESS_ID' with your actual RMV API accessId."
   endpoint = f"{BASE_URL}/departureBoard"
   params = {
        "accessId": ACCESS_ID,
        "id":id,
        "duration": "60",
        "type": "DEP",
        "format": "json",
    }
   try:
        response = requests.get(endpoint, params)
        response.raise_for_status()  # Raise an exception for bad status codes
        data = response.json()
        # Pretty-printing the JSON response can be helpful for debugging
        # print(json.dumps(data, indent=2)) # This can be noisy, let's comment it out.
        return data
   except requests.exceptions.JSONDecodeError:
        return f"Error: Failed to decode JSON. Response text was: {response.text}"
   except requests.exceptions.RequestException as e:
        return f"An error occurred: {e}"





def get_nearbystops(lat, long):
    """
    Searches for nearest staton by lat,long using the RMV API.
    """
    if ACCESS_ID == "YOUR_ACCESS_ID":
        return "Please replace 'YOUR_ACCESS_ID' with your actual RMV API accessId."

    endpoint = f"{BASE_URL}/location.nearbystops"
    params = {
        "accessId": ACCESS_ID,
        "originCoordLong":long,
        "originCoordLat":lat,
        "format": "json",
        "type": "S",
        "maxNo": 1,
    }
    try:
        response = requests.get(endpoint, params)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.json()
    except requests.exceptions.JSONDecodeError:
        return f"Error: Failed to decode JSON. Response text was: {response.text}"
    except requests.exceptions.RequestException as e:
        return f"An error occurred: {e}"

if __name__ == "__main__":
    
    #lat="50.110860"
    #long="8.673280"
    #city = "Trebur"  # Example city

    lat = "49.92919252025804"
    long= "8.411718136778882"
    #stations_in_city = list_stations_in_city(city)
    data = get_nearbystops(lat, long)
    #print(json.dumps(stations_in_city, indent=2, ensure_ascii=False))
    for location in data.get("stopLocationOrCoordLocation", []):
       stop_location = location.get("StopLocation", {})
       name = stop_location.get("name")
       extId = stop_location.get("extId")
       id = stop_location.get("id")
       if name and extId:
            print(f"\nDepartures from: {name} (ID: {id})")
            departures_data = get_departureboard(id)

            # Handle cases where the API call returns an error string
            if isinstance(departures_data, str):
                print(departures_data)
                continue

            # Extract the list of departures, default to empty list if key is missing
            departures = departures_data.get("Departure", [])

            if not departures:
                print("No departures found in the near future.")
                continue

            print("-" * 60)
            for dep in departures:
                line_name = dep.get("name", "N/A")
                direction = dep.get("direction", "N/A")
                scheduled_time = dep.get("time", "")[:5]  # Get HH:MM
                real_time = dep.get("rtTime", "")[:5]     # Get HH:MM

                time_str = scheduled_time
                if real_time and real_time != scheduled_time:
                    time_str = f"{scheduled_time} -> {real_time}"
                elif real_time:
                    time_str = real_time

                print(f"[{time_str}] {line_name.strip():>5} │ {direction}")
            print("-" * 60)
