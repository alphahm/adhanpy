import math
from adhanpy.astronomy.CalendricalHelper import julian_century
from adhanpy.astronomy.Astronomical import (
    apparent_obliquity_of_the_ecliptic,
    apparent_solar_longitude,
    mean_obliquity_of_the_ecliptic,
    mean_sidereal_time,
    mean_solar_longitude,
    mean_lunar_longitude,
    ascending_lunar_node_longitude,
    nutation_in_longitude,
    nutation_in_obliquity,
)
from adhanpy.util.FloatUtil import unwind_angle


class SolarCoordinates:
    def __init__(self, julian_day) -> None:
        julian_centuries = julian_century(julian_day)
        mean_solar = mean_solar_longitude(julian_centuries)
        mean_lunar = mean_lunar_longitude(julian_centuries)
        node_longitude = ascending_lunar_node_longitude(julian_centuries)
        apparent_solar = math.radians(
            apparent_solar_longitude(julian_centuries, mean_solar)
        )
        sidereal_time = mean_sidereal_time(julian_centuries)
        nutation_longitude = nutation_in_longitude(
            mean_solar, mean_lunar, node_longitude
        )
        nutation_obliquity = nutation_in_obliquity(
            mean_solar, mean_lunar, node_longitude
        )
        mean_obliquity = mean_obliquity_of_the_ecliptic(julian_centuries)
        apparent_obliquity = math.radians(
            apparent_obliquity_of_the_ecliptic(julian_centuries, mean_obliquity)
        )

        # Equation from Astronomical Algorithms page 165
        self.declination = math.degrees(
            math.asin(math.sin(apparent_obliquity) * math.sin(apparent_solar))
        )

        # Equation from Astronomical Algorithms page 165
        self.right_ascension = unwind_angle(
            math.degrees(
                math.atan2(
                    math.cos(apparent_obliquity) * math.sin(apparent_solar),
                    math.cos(apparent_solar),
                )
            )
        )

        # Equation from Astronomical Algorithms page 88
        self.apparent_sidereal_time = sidereal_time + (
            (
                (nutation_longitude * 3600)
                * math.cos(math.radians(mean_obliquity + nutation_obliquity))
            )
            / 3600
        )
