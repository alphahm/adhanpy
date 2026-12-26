from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo

import math

import pytest

import adhanpy.util.CalendarUtil as CalendarUtil


def test_rounding_when_second_is_less_than_30():
    date_time = datetime(2015, 1, 1, 10, 2, 29, tzinfo=timezone.utc)
    rounded = CalendarUtil.rounded_minute(date_time)

    assert rounded.minute == 2
    assert rounded.second == 0


def test_rounding_when_second_is_greater_than_30():
    date_time = datetime(2015, 1, 1, 10, 2, 31)
    rounded = CalendarUtil.rounded_minute(date_time)

    assert rounded.minute == 3
    assert rounded.second == 0


def test_rounding_when_second_is_greater_than_30_and_minute_is_59():
    date_time = datetime(2015, 1, 1, 10, 59, 31, tzinfo=timezone.utc)
    rounded = CalendarUtil.rounded_minute(date_time)

    assert rounded.hour == 10
    assert rounded.minute == 59
    assert rounded.second == 0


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
    assert CalendarUtil.hours_to_datetime(date(2015, 7, 12), hours) == expected


@pytest.mark.parametrize("hours", [math.nan, math.inf, -math.inf])
def test_hours_to_datetime_returns_none_for_nan_and_inf(hours):
    assert CalendarUtil.hours_to_datetime(date(2015, 7, 12), hours) is None


def test_hours_to_datetime_ignores_time_and_zone_of_datetime():
    day = datetime(2015, 7, 12, 18, 30, tzinfo=ZoneInfo("Asia/Kolkata"))
    assert CalendarUtil.hours_to_datetime(day, 2.1) == datetime(
        2015, 7, 12, 2, 6, tzinfo=timezone.utc
    )
