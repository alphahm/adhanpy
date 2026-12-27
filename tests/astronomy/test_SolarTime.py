from datetime import date, datetime, timezone, timedelta
import math
import pytest
from adhanpy.astronomy.SolarTime import SolarTime


@pytest.mark.parametrize(
    "day, transit, sunrise, sunset",
    [
        (date(2015, 1, 1), "17:18", "12:25", "22:12"),
        (date(2015, 3, 8), "17:25", "11:36", "23:16"),
        (date(2015, 3, 20), "17:22", "11:19", "23:26"),
        (date(2015, 6, 21), "17:16", "9:59", "24:34"),
        (date(2015, 9, 23), "17:07", "11:03", "23:10"),
        (date(2015, 11, 1), "16:58", "11:37", "22:19"),
        (date(2015, 12, 22), "17:13", "12:21", "22:05"),
        # TODO investigate why the old USNO table gave sunset on 12 July 2015 as 24:32,
        # while the API gives 24:33; the library computes 24:32
    ],
)
def test_transit_sunrise_and_sunset(day, transit, sunrise, sunset, raleigh_coordinates):
    """
    US Naval Observatory one-day tables for Raleigh, North Carolina, 2015, in UTC:
    https://aa.usno.navy.mil/data/RS_OneDay
    """

    # Act
    solar = SolarTime(day, raleigh_coordinates)
    computed_transit = _time_string(solar.transit)
    computed_sunrise = _time_string(solar.sunrise)
    computed_sunset = _time_string(solar.sunset)

    # Assert
    assert computed_transit == transit
    assert computed_sunrise == sunrise
    assert computed_sunset == sunset


@pytest.mark.parametrize(
    "day, angle, after_transit, expected",
    [
        # the sun 6 degrees below the horizon, before sunrise and after sunset
        (date(2015, 1, 1), -6, False, "11:56"),
        (date(2015, 1, 1), -6, True, "22:40"),
        (date(2015, 3, 8), -6, False, "11:10"),
        (date(2015, 3, 8), -6, True, "23:41"),
        (date(2015, 3, 20), -6, False, "10:53"),
        (date(2015, 3, 20), -6, True, "23:52"),
        (date(2015, 6, 21), -6, False, "9:29"),
        (date(2015, 6, 21), -6, True, "25:04"),
        (date(2015, 7, 12), -6, False, "9:38"),
        (date(2015, 7, 12), -6, True, "25:02"),
        (date(2015, 9, 23), -6, False, "10:38"),
        (date(2015, 9, 23), -6, True, "23:36"),
        (date(2015, 11, 1), -6, False, "11:10"),
        (date(2015, 11, 1), -6, True, "22:46"),
        (date(2015, 12, 22), -6, False, "11:53"),
        (date(2015, 12, 22), -6, True, "22:34"),
    ],
)
def test_hour_angle(day, angle, after_transit, expected, raleigh_coordinates):
    """
    US Naval Observatory one-day tables for Raleigh, North Carolina, 2015, in UTC,
    for the sun 6 degrees below the horizon.
    https://aa.usno.navy.mil/data/RS_OneDay
    """

    # Act
    solar = SolarTime(day, raleigh_coordinates)
    computed = _time_string(solar.hour_angle(angle, after_transit))

    # Assert
    assert computed == expected


def test_hour_angle_returns_a_time_when_the_sun_reaches_the_altitude(
    hawaii_coordinates,
):
    """
    At a low enough latitude the sun reaches the altitude, and a time is returned.
    """

    # Arrange
    sun_altitude = -36  # degrees, negative below the horizon
    day = date(2015, 6, 21)

    # Act
    hour_angle = SolarTime(day, hawaii_coordinates).hour_angle(
        sun_altitude, after_transit=True
    )

    # Assert
    assert math.isfinite(hour_angle)


def test_hour_angle_returns_not_a_number_when_the_sun_never_reaches_the_altitude(
    raleigh_coordinates,
):
    """
    At a higher latitude on the same day the sun never reaches the altitude.
    """

    # Arrange
    sun_altitude = -36  # degrees, negative below the horizon
    day = date(2015, 6, 21)

    # Act
    hour_angle = SolarTime(day, raleigh_coordinates).hour_angle(
        sun_altitude, after_transit=True
    )

    # Assert
    assert math.isnan(hour_angle)


def test_right_ascension_edge_case(raleigh_coordinates):
    for day_offset in range(365):
        # Act
        time = SolarTime(
            _make_date_with_offset(2016, 1, 1, day_offset), raleigh_coordinates
        )

        # Assert
        if day_offset > 0:
            # transit from one day to another should not differ more than one minute
            assert abs(time.transit - previous_time.transit) < (1.0 / 60.0)

            # sunrise and sunset from one day to another should not differ more than two minutes
            assert abs(time.sunrise - previous_time.sunrise) < (2.0 / 60.0)
            assert abs(time.sunset - previous_time.sunset) < (2.0 / 60.0)

        previous_time = time


@pytest.mark.parametrize(
    "day, sunrise, sunset",
    [
        (date(2015, 1, 1), "16:58", "27:54"),
        (date(2015, 3, 20), "16:26", "28:33"),
        (date(2015, 4, 2), "16:15", "28:37"),
        (date(2015, 4, 3), "16:14", "28:37"),
        (date(2015, 6, 21), "15:44", "29:05"),
        (date(2015, 9, 23), "16:11", "28:18"),
        (date(2015, 12, 22), "16:53", "27:48"),
        (date(2015, 12, 31), "16:57", "27:53"),
    ],
)
def test_sunrise_and_sunset(day, sunrise, sunset, hawaii_coordinates):
    """
    US Naval Observatory one-year table for Kukuihaele, Hawaii, 2015, in
    local standard time (UTC-10), shifted by 10 hours to UTC:
    https://aa.usno.navy.mil/data/RS_OneYear
    """

    # Act
    solar = SolarTime(day, hawaii_coordinates)
    computed_sunrise = _time_string(solar.sunrise)
    computed_sunset = _time_string(solar.sunset)

    # Assert
    assert computed_sunrise == sunrise
    assert computed_sunset == sunset


def _make_date_with_offset(year: int, month: int, day: int, offset: int):
    date_time = datetime(year, month, day, tzinfo=timezone.utc)

    date_time_offset = date_time + timedelta(days=offset)
    return date_time_offset.date()


def _time_string(when: float) -> str:
    """
    Format float hours as H:MM, rounded to the minute, or "" when there is no solution.
    Hours count from UTC midnight and may run past 24, so 28:37 is 04:37 UTC the next day.
    """
    if math.isnan(when) or math.isinf(when):
        return ""

    hours, remainder = divmod(math.floor(when * 60 * 60), 3600)
    minutes, seconds = divmod(remainder, 60)

    return f"{hours}:{int(minutes + round(seconds / 60.0)):0>2d}"
