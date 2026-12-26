from datetime import date, datetime, timedelta, timezone
import math


def rounded_minute(when: datetime) -> datetime:
    """
    Round the seconds of a datetime object to 0 or 1 minute
    and add it to the datetime's minutes when possible or
    drop the seconds
    when: datetime object
    return: datetime object with seconds rounded to the nearest minute
    """
    minute = when.minute
    second = when.second

    try:
        rounded = when.replace(minute=int(minute + round(second / 60)), second=0)
    except ValueError:
        rounded = when.replace(second=0)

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
