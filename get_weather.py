"""
Builds data loader from meteostat
"""


import meteostat as ms
import pandas as pd
from datetime import datetime


class GetHourlyData:

    def __init__(self,
                 latitude: float,
                 longitude: float,
                 elevation: int,
                 start: datetime,
                 end: datetime
            ):
        self.latitude = latitude
        self.longitude = longitude
        self.elevation = elevation
        self.start = start
        self.end = end

    

    def get_hourly_data(
            self,
            parameters: list
    ) -> tuple[pd.DataFrame, pd.DataFrame]:
        """
        Pulls hourly weather data from meteostat.

        Parameters
        ----------
        parameters : list of desired meteostat parameters

        Returns
        -------
        weather_df : DataFrame containing the weather data from meteostat
        stations : DataFrame containign the data of nearby stations
        """

        point = ms.Point(self.latitude, self.longitude, self.elevation)
        stations = ms.stations.nearby(point, limit=5)    # Fetch the limit=n nearest stations
        ts = ms.hourly(stations, self.start, self.end, parameters=parameters)
        weather_df = ms.interpolate(ts, point).fetch()

        return weather_df, stations

