import pytest
import adhanpy.astronomy.Astronomical as Astronomical
import adhanpy.util.FloatUtil as FloatUtil
import adhanpy.astronomy.CalendricalHelper as CalendricalHelper
from adhanpy.astronomy.SolarCoordinates import SolarCoordinates
from adhanpy.data.Coordinates import Coordinates


def test_solar_coordinates():

    # values from Astronomical Algorithms page 165
    julian_day_number = CalendricalHelper.julian_day(1992, 10, 13)
    solar = SolarCoordinates(julian_day_number)
    julian_centuries = CalendricalHelper.julian_century(julian_day_number)

    mean_solar_longitude = Astronomical.mean_solar_longitude(julian_centuries)
    mean_obliquity = Astronomical.mean_obliquity_of_the_ecliptic(julian_centuries)
    apparent_obliquity = Astronomical.apparent_obliquity_of_the_ecliptic(
        julian_centuries, mean_obliquity
    )
    mean_anomaly = Astronomical.mean_solar_anomaly(julian_centuries)
    equation_of_the_center = Astronomical.solar_equation_of_the_center(
        julian_centuries, mean_anomaly
    )
    apparent_solar_longitude = Astronomical.apparent_solar_longitude(
        julian_centuries, mean_solar_longitude
    )
    declination = solar.declination
    right_ascension = FloatUtil.unwind_angle(solar.right_ascension)

    assert julian_centuries == pytest.approx(-0.072183436, abs=1e-11)
    assert mean_solar_longitude == pytest.approx(201.80720, abs=1e-5)
    assert mean_obliquity == pytest.approx(23.44023, abs=1e-5)
    assert apparent_obliquity == pytest.approx(23.43999, abs=1e-5)
    assert mean_anomaly == pytest.approx(278.99397, abs=1e-5)
    assert equation_of_the_center == pytest.approx(-1.89732, abs=1e-5)

    # lower accuracy than desired
    assert apparent_solar_longitude == pytest.approx(199.90895, abs=2e-5)
    assert declination == pytest.approx(-7.78507, abs=1e-5)
    assert right_ascension == pytest.approx(198.38083, abs=1e-5)

    # values from Astronomical Algorithms page 88
    julian_day_number = CalendricalHelper.julian_day(1987, 4, 10)
    solar = SolarCoordinates(julian_day_number)
    julian_centuries = CalendricalHelper.julian_century(julian_day_number)

    mean_sidereal_time = Astronomical.mean_sidereal_time(julian_centuries)
    apparent_sidereal_time = solar.apparent_sidereal_time
    ascending_node_longitude = Astronomical.ascending_lunar_node_longitude(
        julian_centuries
    )
    mean_obliquity = Astronomical.mean_obliquity_of_the_ecliptic(julian_centuries)
    mean_solar_longitude = Astronomical.mean_solar_longitude(julian_centuries)
    mean_lunar_longitude = Astronomical.mean_lunar_longitude(julian_centuries)
    nutation_in_longitude = Astronomical.nutation_in_longitude(
        mean_solar_longitude, mean_lunar_longitude, ascending_node_longitude
    )
    nutation_in_obliquity = Astronomical.nutation_in_obliquity(
        mean_solar_longitude, mean_lunar_longitude, ascending_node_longitude
    )
    obliquity = mean_obliquity + nutation_in_obliquity

    assert mean_sidereal_time == pytest.approx(197.693195, abs=1e-6)
    assert apparent_sidereal_time == pytest.approx(197.6922295833, abs=1e-4)

    # values from Astronomical Algorithms page 148
    assert ascending_node_longitude == pytest.approx(11.2531, abs=1e-4)
    assert nutation_in_longitude == pytest.approx(-0.0010522, abs=1e-4)
    assert nutation_in_obliquity == pytest.approx(0.0026230556, abs=1e-5)
    assert mean_obliquity == pytest.approx(23.4409463889, abs=1e-6)
    assert obliquity == pytest.approx(23.4435694444, abs=1e-5)


def test_altitude_of_celestial_body():
    latitude = 38 + (55 / 60.0) + (17.0 / 3600)
    declination = -6 - (43 / 60.0) - (11.61 / 3600)
    hour_angle = 64.352133
    altitude = Astronomical.altitude_of_celestial_body(
        latitude, declination, hour_angle
    )
    assert altitude == pytest.approx(15.1249, abs=1e-4)


def test_transit_and_hour_angle():
    # alues from Astronomical Algorithms page 103
    longitude = -71.0833
    sidereal_time = 177.74208
    previous_right_ascension = 40.68021
    right_ascension = 41.73129
    next_right_ascension = 42.78204
    approximate_transit = Astronomical.approximate_transit(
        longitude, sidereal_time, right_ascension
    )

    assert approximate_transit == pytest.approx(0.81965, abs=1e-5)

    transit = (
        Astronomical.corrected_transit(
            approximate_transit,
            longitude,
            sidereal_time,
            right_ascension,
            previous_right_ascension,
            next_right_ascension,
        )
        / 24
    )

    assert transit == pytest.approx(0.81980, abs=1e-5)

    previous_declination = 18.04761
    declination = 18.44092
    next_declination = 18.82742

    rise = (
        Astronomical.corrected_hour_angle(
            approximate_transit,
            -0.5667,
            Coordinates(42.3333, longitude),
            False,
            sidereal_time,
            right_ascension,
            previous_right_ascension,
            next_right_ascension,
            declination,
            previous_declination,
            next_declination,
        )
        / 24
    )
    assert rise == pytest.approx(0.51766, abs=1e-5)


def test_interpolation():
    # values from Astronomical Algorithms page 25
    interpolated_value_1 = Astronomical.interpolate(
        0.877366, 0.884226, 0.870531, 4.35 / 24
    )
    interpolated_value_2 = Astronomical.interpolate(1, -1, 3, 0.6)

    assert interpolated_value_1 == pytest.approx(0.876125, abs=1e-6)
    assert interpolated_value_2 == pytest.approx(2.2, abs=1e-6)


def test_angle_interpolation():
    interpolated_angle_1 = Astronomical.interpolate_angles(1, -1, 3, 0.6)
    assert interpolated_angle_1 == pytest.approx(2.2, abs=1e-6)

    interpolated_angle_2 = Astronomical.interpolate_angles(1, 359, 3, 0.6)
    assert interpolated_angle_2 == pytest.approx(2.2, abs=1e-6)
