from datetime import date, datetime, timedelta, timezone
import math


def rounded_minute(when: datetime) -> datetime:
    """
    Round the datetime to the nearest minute, half-up: seconds 0-29 round
    down and 30-59 round up. Seconds and microseconds are cleared, and the
    result carries across hour, day, month and year while keeping the timezone.
    when: datetime object
    return: datetime object rounded to the nearest minute
    """
    rounded = when.replace(second=0, microsecond=0)
    if when.second >= 30:
        rounded += timedelta(minutes=1)

    return rounded


def hours_to_datetime(day: date, hours: float) -> datetime | None:
    """
    Return UTC midnight of day plus hours, truncated to whole seconds,
    or None for inf and nan
    """
    if math.isinf(hours) or math.isnan(hours):
        return None

    midnight = datetime(day.year, day.month, day.day, tzinfo=timezone.utc)
    return midnight + timedelta(seconds=math.floor(hours * 60 * 60))
