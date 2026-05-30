"""
File to produce hourly weather report for a given point.

Pulls from meteostat DB public weather records.
"""


from get_weather import GetHourlyData
from utils import kmh_to_beaufort, deg_to_compass, coco_convert

from datetime import datetime
import meteostat as ms
from sunrisesunset import SunriseSunset
from zoneinfo import ZoneInfo


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# Config
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

SEPARATOR = "=" * 60
THIN = "-" * 60

def header(title):
    print(f"\n{SEPARATOR}")
    print(f" {title}")
    print(SEPARATOR)

def subheader(title):
    print(f"\n{THIN}")
    print(f" {title}")
    print(THIN)

degree_sign = u"\N{DEGREE SIGN}"

# Desired measurements. NOTE snow and vsby are not available in this program due to meteostat not storing these values in
# the same way. 
parameters=[ms.Parameter.TEMP,
            ms.Parameter.PRCP,
            ms.Parameter.SNOW,
            ms.Parameter.WSPD,
            ms.Parameter.WDIR,
            ms.Parameter.CLDC,
            ms.Parameter.VSBY,
            ms.Parameter.COCO
        ]

column_names = {
    "temp": "Temperature (°C)",
    "dwpt": "Dew Point (°C)",
    "rhum": "Relative Humidity (%)",
    "prcp": "Precipitation (mm)",
    "snow": "Snowfall (mm)",
    "wdir": "Wind Direction",
    "wspd": "Wind Speed (Beaufort)",
    "wpgt": "Wind Gust (km/h)",
    "pres": "Air Pressure (hPa)",
    "tsun": "Sunshine Duration (minutes)",
    "coco": "Weather Condition",
    "cldc": "Cloud Cover (okta)"
}

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# Find Location
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
header("Initialising...")
print("""Hello. Let's find the weather data!""")

def get_coord_values(
        prompt: str,
        min_val: float,
        max_val: float,
        value_type=float
    ) -> float:
    """
    Used for collecting latitude and longitude from user input, and ensuring values are consistent.

    Parameters
    ----------
    prompt : the string to be displayed suggesting user input E.g. "Latitude: "
    min_val : the minimum value of the quantity E.g. -90 (degrees) for latitude
    max_val : the maximum value of the quantity E.g. 90 (degrees) for latitude
    """
    while True:
        try:
            value = value_type(float(input(prompt)))

            if min_val <= value <= max_val:
                return value

            print(
                f"\nValue {value} is not in the valid range "
                f"[{min_val}, {max_val}]. Please try again."
            )

        except ValueError:
            print(f"\nPlease enter a valid number.")

def get_dates(prompt: str) -> datetime:
    """
    Function for collecting datetime object from user input.
    """
    while True:
        try:
            user_input = input(prompt)
            return datetime.strptime(user_input, "%Y-%m-%d %H:%M")
        except ValueError:
            print("\nPlease use the format YYYY-MM-DD HH:MM")

# Loop through values and retry if user input is incorrect
while True:

    latitude = get_coord_values(f"\nLatitude ({degree_sign}): ", -90, 90)
    longitude = get_coord_values(f"Longitude ({degree_sign}): ", -180, 180)

    # Collect elevation from user input
    while True:
        elevation = int(float(input("Elevation (m):")))
        if  -5 <= elevation <= 1345:      # bounds are in place for UK ecological surveys. -5 covers the lowest survey point in the UK. 1345 is the peak of Ben Nevis.
            break
        print(f"Elevation {elevation} m is out of UK bounds. Please enter a valid elevation.")

    while True:

        start = get_dates(
            "Start date and time (YYYY-MM-DD HH:MM): "
        )

        end = get_dates(
            "End date and time (YYYY-MM-DD HH:MM): "
        )

        if end > start:
            break
        print("End date must be after start date. Please try again.")

    print("\nPlease Confirm:")
    print(f"Latitude: {latitude} {degree_sign}")
    print(f"Longitude: {longitude} {degree_sign}")
    print(f"Elevation: {elevation} m")
    print(f"Start Date: {start}")
    print(f"End Date: {end}")

    confirm = input("Are these values correct? (y/n): ").strip().lower()

    if confirm == "y":
        break
    else:
        print("\nNo? Let's take it from the top!")

print("\nValues confirmed.")

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# Get station data
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

header("Searching for nearby stations...")

loader = GetHourlyData(latitude, longitude, elevation, start, end)

weather_df, stations = loader.get_hourly_data(parameters=parameters)

if weather_df is None or weather_df.empty:
    print("\nNo data found for this location and date range.")
    exit()

station_list = stations['name'].values.tolist()
subheader("Nearest 5 stations: ")
print(f"\nStation name | id | Country | Region | Distance from Point")
print(f" {THIN}")
for i in range(0, len(station_list)):
    station_name = stations['name'].iloc[i]
    station_id = stations.iloc[i].name
    country = stations['country'].iloc[i]
    region = stations['region'].iloc[i]
    distance = stations['distance'].iloc[i]
    print(f"{station_name} | {station_id} | {country} | {region} | {distance / 1000} km")
print(f"\nUsing Nearest Station: {station_list[0]}")
print(f" {THIN}")


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# Report
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

rs = SunriseSunset(start.replace(tzinfo=ZoneInfo("Europe/London")), latitude, longitude)
rise_time, set_time = rs.sun_rise_set
weather_df["wspd"] = weather_df["wspd"].apply(kmh_to_beaufort)
weather_df["wdir"] = weather_df["wdir"].apply(deg_to_compass)
weather_df["coco"] = weather_df["coco"].apply(coco_convert)
header(f"Date: {start:%Y-%m-%d} | Sunrise: {rise_time: %H:%M} | Sunset: {set_time: %H:%M}")
for timestamp, row in weather_df.iterrows():
    print(f"\n===== {timestamp:%H}:00 =====")

    for column, value in row.items():
        label = column_names.get(column, column)
        print(f"{label:<30}: {value}")



