"""
Useful functions to be called in the run.py file.
"""


def kmh_to_beaufort(wind_speed: float) -> int:
    """
    Conversion function from km/h to the Beaufort scale for wind speed.
    """
    if wind_speed < 1:
        return 0
    elif wind_speed < 6:
        return 1
    elif wind_speed < 11:
        return 2
    elif wind_speed < 19:
        return 3
    elif wind_speed < 30:
        return 4
    elif wind_speed < 39:
        return 5
    elif wind_speed < 50:
        return 6
    elif wind_speed < 61:
        return 7
    elif wind_speed < 74:
        return 8
    elif wind_speed < 88:
        return 9
    elif wind_speed < 102:
        return 10
    elif wind_speed < 117:
        return 11
    else:
        return 12
    
def deg_to_compass(direction: float) -> str:
    """
    Conversion function from degrees to relative compass position.
    """
    if 348.75 <= direction <= 360 or 0 <= direction < 11.25:
        return "N"
    elif direction < 33.75:
        return "NNE"
    elif direction < 56.25:
        return "NE"
    elif direction < 78.75:
        return "ENE"
    elif direction < 101.25:
        return "E"
    elif direction < 123.75:
        return "ESE"
    elif direction < 146.25:
        return "SE"
    elif direction < 168.75:
        return "SSE"
    elif direction < 191.25:
        return "S"
    elif direction < 213.75:
        return "SSW"
    elif direction < 236.25:
        return "SW"
    elif direction < 258.75:
        return "WSW"
    elif direction < 281.25:
        return "W"
    elif direction < 303.75:
        return "WNW"
    elif direction < 326.25:
        return "NW"
    else:
        return "NNW"
    
def coco_convert(code: int) -> str:
    """
    Converts the WMO Weather Condition Codes to str outputs for readability.
    """
    if code == 1:
        return "Clear"
    elif code == 2:
        return "Fair"
    elif code == 3:
        return "Cloudy"
    elif code == 4:
        return "Overcast"
    elif code == 5:
        return "Fog"
    elif code == 6:
        return "Freezing Fog"
    elif code == 7:
        return "Light Rain"
    elif code == 8:
        return "Rain"
    elif code == 9:
        return "Heavy Rain"
    elif code == 10:
        return "Freezing Rain"
    elif code == 11:
        return "Heavy Freezing Rain"
    elif code == 12:
        return "Sleet"
    elif code == 13:
        return "Heavy Sleet"
    elif code == 14:
        return "Light Snowfall"
    elif code == 15:
        return "Snowfall"
    elif code == 16:
        return "Heavy Snowfall"
    elif code == 17:
        return "Rain Shower"
    elif code == 18:
        return "Heavy Rain Shower"
    elif code == 19:
        return "Sleet Shower"
    elif code == 20:
        return "Heavy Sleet Shower"
    elif code == 21:
        return "Snow Shower"
    elif code == 22:
        return "Heavy Snow Shower"
    elif code == 23:
        return "Lightning"
    elif code == 24:
        return "Hail"
    elif code == 25:
        return "Thunderstorm"
    elif code == 26:
        return "Heavy Thunderstorm"
    else:
        return "Storm"