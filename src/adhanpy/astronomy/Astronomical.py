from adhanpy.data.Coordinates import Coordinates
from adhanpy.util.FloatUtil import closest_angle, unwind_angle, normalize_with_bound
import math


def mean_solar_longitude(julian_centuries: float) -> float:
    # Equation from Astronomical Algorithms page 163
    term1 = 280.4664567
    term2 = 36000.76983 * julian_centuries
    term3 = 0.0003032 * (julian_centuries**2)
    mean_longitude = term1 + term2 + term3
    return unwind_angle(mean_longitude)


def mean_lunar_longitude(julian_centuries: float) -> float:
    # Equation from Astronomical Algorithms page 144
    term1 = 218.3165
    term2 = 481267.8813 * julian_centuries
    mean_longitude = term1 + term2
    return unwind_angle(mean_longitude)


def ascending_lunar_node_longitude(julian_centuries: float) -> float:
    # Equation from Astronomical Algorithms page 144
    term1 = 125.04452
    term2 = 1934.136261 * julian_centuries
    term3 = 0.0020708 * (julian_centuries**2)
    term4 = (julian_centuries**3) / 450000
    node_longitude = term1 - term2 + term3 + term4
    return unwind_angle(node_longitude)


def apparent_solar_longitude(julian_centuries: float, mean_longitude: float) -> float:
    longitude = mean_longitude + solar_equation_of_the_center(
        julian_centuries, mean_solar_anomaly(julian_centuries)
    )
    node_longitude = 125.04 - (1934.136 * julian_centuries)
    apparent_longitude = (
        longitude - 0.00569 - (0.00478 * math.sin(math.radians(node_longitude)))
    )
    return unwind_angle(apparent_longitude)


def solar_equation_of_the_center(julian_centuries: float, mean_anomaly: float) -> float:
    # Equation from Astronomical Algorithms page 164
    mean_anomaly_radians = math.radians(mean_anomaly)
    term1 = (
        1.914602 - (0.004817 * julian_centuries) - (0.000014 * (julian_centuries**2))
    ) * math.sin(mean_anomaly_radians)
    term2 = (0.019993 - (0.000101 * julian_centuries)) * math.sin(
        2 * mean_anomaly_radians
    )
    term3 = 0.000289 * math.sin(3 * mean_anomaly_radians)
    return term1 + term2 + term3


def mean_solar_anomaly(julian_centuries: float) -> float:
    # Equation from Astronomical Algorithms page 163
    term1 = 357.52911
    term2 = 35999.05029 * julian_centuries
    term3 = 0.0001537 * (julian_centuries**2)
    mean_anomaly = term1 + term2 - term3
    return unwind_angle(mean_anomaly)


def mean_sidereal_time(julian_centuries: float) -> float:
    # Equation from Astronomical Algorithms page 165
    julian_day_number = (julian_centuries * 36525) + 2451545.0
    term1 = 280.46061837
    term2 = 360.98564736629 * (julian_day_number - 2451545)
    term3 = 0.000387933 * (julian_centuries**2)
    term4 = (julian_centuries**3) / 38710000
    sidereal_time = term1 + term2 + term3 - term4
    return unwind_angle(sidereal_time)


def nutation_in_longitude(
    solar_longitude: float, lunar_longitude: float, node_longitude: float
) -> float:
    # Equation from Astronomical Algorithms page 144
    term1 = (-17.2 / 3600) * math.sin(math.radians(node_longitude))
    term2 = (1.32 / 3600) * math.sin(2 * math.radians(solar_longitude))
    term3 = (0.23 / 3600) * math.sin(2 * math.radians(lunar_longitude))
    term4 = (0.21 / 3600) * math.sin(2 * math.radians(node_longitude))
    return term1 - term2 - term3 + term4


def nutation_in_obliquity(
    solar_longitude: float, lunar_longitude: float, node_longitude: float
) -> float:
    # Equation from Astronomical Algorithms page 144
    term1 = (9.2 / 3600) * math.cos(math.radians(node_longitude))
    term2 = (0.57 / 3600) * math.cos(2 * math.radians(solar_longitude))
    term3 = (0.10 / 3600) * math.cos(2 * math.radians(lunar_longitude))
    term4 = (0.09 / 3600) * math.cos(2 * math.radians(node_longitude))
    return term1 + term2 + term3 - term4


def mean_obliquity_of_the_ecliptic(julian_centuries: float) -> float:
    # Equation from Astronomical Algorithms page 147
    term1 = 23.439291
    term2 = 0.013004167 * julian_centuries
    term3 = 0.0000001639 * (julian_centuries**2)
    term4 = 0.0000005036 * (julian_centuries**3)
    return term1 - term2 - term3 + term4


def apparent_obliquity_of_the_ecliptic(
    julian_centuries: float, mean_obliquity: float
) -> float:
    # Equation from Astronomical Algorithms page 165
    node_longitude = 125.04 - (1934.136 * julian_centuries)
    return mean_obliquity + (0.00256 * math.cos(math.radians(node_longitude)))


def altitude_of_celestial_body(
    latitude: float, declination: float, hour_angle: float
) -> float:
    # Equation from Astronomical Algorithms page 93
    term1 = math.sin(math.radians(latitude)) * math.sin(math.radians(declination))
    term2 = (
        math.cos(math.radians(latitude))
        * math.cos(math.radians(declination))
        * math.cos(math.radians(hour_angle))
    )
    return math.degrees(math.asin(term1 + term2))


def approximate_transit(
    longitude: float, sidereal_time_at_zero_hours: float, right_ascension: float
) -> float:
    # Equation from page Astronomical Algorithms 102
    west_longitude = longitude * -1
    return normalize_with_bound(
        (right_ascension + west_longitude - sidereal_time_at_zero_hours) / 360, 1
    )


def corrected_transit(
    approximate_transit_time: float,
    longitude: float,
    sidereal_time_at_zero_hours: float,
    right_ascension: float,
    previous_right_ascension: float,
    next_right_ascension: float,
) -> float:
    # Equation from page Astronomical Algorithms 102
    west_longitude = longitude * -1
    sidereal_time = unwind_angle(
        sidereal_time_at_zero_hours + (360.985647 * approximate_transit_time)
    )
    interpolated_right_ascension = unwind_angle(
        interpolate_angles(
            right_ascension,
            previous_right_ascension,
            next_right_ascension,
            approximate_transit_time,
        )
    )
    hour_angle = closest_angle(
        sidereal_time - west_longitude - interpolated_right_ascension
    )
    transit_offset = hour_angle / -360
    return (approximate_transit_time + transit_offset) * 24


def interpolate(
    value: float, previous_value: float, next_value: float, fraction: float
) -> float:
    # Equation from Astronomical Algorithms page 24
    first_difference = value - previous_value
    second_difference = next_value - value
    difference_change = second_difference - first_difference
    return value + (
        (fraction / 2)
        * (first_difference + second_difference + (fraction * difference_change))
    )


def interpolate_angles(
    value: float, previous_value: float, next_value: float, fraction: float
) -> float:
    # Equation from Astronomical Algorithms page 24
    first_difference = unwind_angle(value - previous_value)
    second_difference = unwind_angle(next_value - value)
    difference_change = second_difference - first_difference
    return value + (
        (fraction / 2)
        * (first_difference + second_difference + (fraction * difference_change))
    )


def corrected_hour_angle(
    approximate_transit_time: float,
    altitude: float,
    coordinates: Coordinates,
    afterTransit: bool,
    sidereal_time_at_zero_hours: float,
    right_ascension: float,
    previous_right_ascension: float,
    next_right_ascension: float,
    declination: float,
    previous_declination: float,
    next_declination: float,
) -> float:
    # Equation from page Astronomical Algorithms 102
    west_longitude = coordinates.longitude * -1
    term1 = math.sin(math.radians(altitude)) - (
        math.sin(math.radians(coordinates.latitude))
        * math.sin(math.radians(declination))
    )
    term2 = math.cos(math.radians(coordinates.latitude)) * math.cos(
        math.radians(declination)
    )
    try:
        target_hour_angle = math.degrees(math.acos(term1 / term2))
        fraction_of_day = (
            approximate_transit_time + (target_hour_angle / 360)
            if afterTransit
            else approximate_transit_time - (target_hour_angle / 360)
        )
        sidereal_time = unwind_angle(
            sidereal_time_at_zero_hours + (360.985647 * fraction_of_day)
        )
        interpolated_right_ascension = unwind_angle(
            interpolate_angles(
                right_ascension,
                previous_right_ascension,
                next_right_ascension,
                fraction_of_day,
            )
        )
        interpolated_declination = interpolate(
            declination,
            previous_declination,
            next_declination,
            fraction_of_day,
        )
        hour_angle = sidereal_time - west_longitude - interpolated_right_ascension
        body_altitude = altitude_of_celestial_body(
            coordinates.latitude, interpolated_declination, hour_angle
        )
        term3 = body_altitude - altitude
        term4 = (
            360
            * math.cos(math.radians(interpolated_declination))
            * math.cos(math.radians(coordinates.latitude))
            * math.sin(math.radians(hour_angle))
        )
        correction = term3 / term4
    except:
        return math.nan

    return (fraction_of_day + correction) * 24
