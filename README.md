# UK Hourly Weather Tool For Ecological Surveys

A command-line tool that fetches and displays hourly historical weather data for any UK location, powered by the Meteostat API.

## Process

- Takes a latitude, longitude, elevation, and date range as input
- Finds the 5 nearest weather stations to the given coordinates
- Interpolates hourly weather data across those stations
- Displays data including temperature, precipitation, wind speed and direction, cloud cover, and weather condition
- Shows sunrise and sunset times for the given date and location

## Requirements

- Python 3.12+
- Dependencies listed in `requirements.txt`

## Setup

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/hughesg14/weather-tool.git
cd weather-tool
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python run.py
```

Follow the prompts to enter your location coordinates and date range.

## Inputs

| Input | Format | Example |
|-------|--------|---------|
| Latitude | Decimal degrees | 51.5 |
| Longitude | Decimal degrees | -0.12 |
| Elevation | Metres above sea level | 20 |
| Start date | YYYY-MM-DD HH:MM | 2026-05-15 00:00 |
| End date | YYYY-MM-DD HH:MM | 2026-05-15 23:00 |

## Output

Hourly data is displayed for each hour in the requested range, including:

- Temperature (°C)
- Precipitation (mm)
- Wind speed (Beaufort scale)
- Wind direction (compass bearing)
- Cloud cover (oktas)
- Weather condition

## Notes

- Coordinates and elevation should be within the UK limits
- Date ranges must be historical — Meteostat does not provide forecast data
- Data availability depends on proximity to a weather station
