from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import math

import pytest

import adhanpy.util.CalendarUtil as CalendarUtil


def test_rounding_when_second_is_less_than_30():
    # Arrange
    date_time = datetime(2015, 1, 1, 10, 2, 29, tzinfo=timezone.utc)

    # Act
    rounded = CalendarUtil.rounded_minute(date_time)

    # Assert
    assert rounded.minute == 2
    assert rounded.second == 0


def test_rounding_when_second_is_greater_than_30():
    # Arrange
    date_time = datetime(2015, 1, 1, 10, 2, 31)

    # Act
    rounded = CalendarUtil.rounded_minute(date_time)

    # Assert
    assert rounded.minute == 3
    assert rounded.second == 0


def test_rounding_when_second_is_greater_than_30_and_minute_is_59():
    # Arrange
    date_time = datetime(2015, 1, 1, 10, 59, 31, tzinfo=timezone.utc)

    # Act
    rounded = CalendarUtil.rounded_minute(date_time)

    # Assert
    assert rounded.hour == 11
    assert rounded.minute == 0
    assert rounded.second == 0


@pytest.mark.parametrize(
    "date_time, expected",
    [
        (datetime(2015, 1, 1, 10, 2, 29), datetime(2015, 1, 1, 10, 2)),
        (
            datetime(2015, 1, 1, 10, 2, 29, 999999),
            datetime(2015, 1, 1, 10, 2),
        ),
        (datetime(2015, 1, 1, 10, 2, 30), datetime(2015, 1, 1, 10, 3)),
        (datetime(2015, 1, 1, 10, 2, 31), datetime(2015, 1, 1, 10, 3)),
        (datetime(2015, 1, 1, 10, 59, 30), datetime(2015, 1, 1, 11, 0)),
        (datetime(2015, 1, 1, 10, 59, 31), datetime(2015, 1, 1, 11, 0)),
        (datetime(2015, 1, 1, 23, 59, 30), datetime(2015, 1, 2, 0, 0)),
        (datetime(2015, 1, 1, 23, 59, 31), datetime(2015, 1, 2, 0, 0)),
        (
            datetime(2015, 12, 31, 23, 59, 30),
            datetime(2016, 1, 1, 0, 0),
        ),
        (
            datetime(2015, 1, 31, 23, 59, 31),
            datetime(2015, 2, 1, 0, 0),
        ),
        (
            datetime(2015, 1, 1, 10, 2, 30, 500000),
            datetime(2015, 1, 1, 10, 3),
        ),
    ],
)
def test_rounded_minute_half_up_and_carry(date_time, expected):
    # Arrange
    # date_time and expected come from the parametrised cases

    # Act / Assert
    assert CalendarUtil.rounded_minute(date_time) == expected


def test_rounded_minute_preserves_timezone():
    # Arrange
    zone = ZoneInfo("Europe/London")
    date_time = datetime(2015, 7, 1, 10, 59, 30, tzinfo=zone)

    # Act
    rounded = CalendarUtil.rounded_minute(date_time)

    # Assert
    assert rounded == datetime(2015, 7, 1, 11, 0, tzinfo=zone)
    assert rounded.tzinfo is zone
    assert rounded.utcoffset() == timedelta(hours=1)


@pytest.mark.parametrize(
    "hours, expected",
    [
        (15.199, datetime(2015, 7, 12, 15, 11, 56, tzinfo=timezone.utc)),
        (1.0084, datetime(2015, 7, 12, 1, 0, 30, tzinfo=timezone.utc)),
        (1.0083, datetime(2015, 7, 12, 1, 0, 29, tzinfo=timezone.utc)),
        (2.1, datetime(2015, 7, 12, 2, 6, tzinfo=timezone.utc)),
        (3.5, datetime(2015, 7, 12, 3, 30, tzinfo=timezone.utc)),
        (-1.5, datetime(2015, 7, 11, 22, 30, tzinfo=timezone.utc)),
        (24.5, datetime(2015, 7, 13, 0, 30, tzinfo=timezone.utc)),
    ],
)
def test_hours_to_datetime(hours, expected):
    # Arrange
    # hours and expected come from the parametrised cases

    # Act / Assert
    assert CalendarUtil.hours_to_datetime(date(2015, 7, 12), hours) == expected


@pytest.mark.parametrize("hours", [math.nan, math.inf, -math.inf])
def test_hours_to_datetime_returns_none_for_nan_and_inf(hours):
    # Arrange
    # hours comes from the parametrised cases

    # Act / Assert
    assert CalendarUtil.hours_to_datetime(date(2015, 7, 12), hours) is None


def test_hours_to_datetime_ignores_time_and_zone_of_datetime():
    # Arrange
    day = datetime(2015, 7, 12, 18, 30, tzinfo=ZoneInfo("Asia/Kolkata"))

    # Act / Assert
    assert CalendarUtil.hours_to_datetime(day, 2.1) == datetime(
        2015, 7, 12, 2, 6, tzinfo=timezone.utc
    )
