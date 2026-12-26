import calendar
from datetime import datetime, timedelta


def days_since_solstice(day_of_year: int, year: int, latitude: float) -> int:
    northern_offset = 10
    is_leap_year = calendar.isleap(year)

    southern_offset = 173 if is_leap_year else 172
    days_in_year = 366 if is_leap_year else 365

    if latitude >= 0:
        days_since_solstice = day_of_year + northern_offset
        if days_since_solstice >= days_in_year:
            days_since_solstice = days_since_solstice - days_in_year
    else:
        days_since_solstice = day_of_year - southern_offset
        if days_since_solstice < 0:
            days_since_solstice = days_since_solstice + days_in_year

    return days_since_solstice


def season_adjusted_morning_twilight(
    latitude: float, day_of_year: int, year: int, sunrise: datetime
):
    adjustment_at_day_0 = 75 + ((28.65 / 55.0) * abs(latitude))
    adjustment_at_day_91 = 75 + ((19.44 / 55.0) * abs(latitude))
    adjustment_at_day_137 = 75 + ((32.74 / 55.0) * abs(latitude))
    adjustment_at_day_183 = 75 + ((48.10 / 55.0) * abs(latitude))

    # final double adjustment;
    solstice_days = days_since_solstice(day_of_year, year, latitude)

    if solstice_days < 91:
        adjustment = (
            adjustment_at_day_0
            + (adjustment_at_day_91 - adjustment_at_day_0) / 91.0 * solstice_days
        )
    elif solstice_days < 137:
        adjustment = adjustment_at_day_91 + (
            adjustment_at_day_137 - adjustment_at_day_91
        ) / 46.0 * (solstice_days - 91)
    elif solstice_days < 183:
        adjustment = adjustment_at_day_137 + (
            adjustment_at_day_183 - adjustment_at_day_137
        ) / 46.0 * (solstice_days - 137)
    elif solstice_days < 229:
        adjustment = adjustment_at_day_183 + (
            adjustment_at_day_137 - adjustment_at_day_183
        ) / 46.0 * (solstice_days - 183)
    elif solstice_days < 275:
        adjustment = adjustment_at_day_137 + (
            adjustment_at_day_91 - adjustment_at_day_137
        ) / 46.0 * (solstice_days - 229)
    else:
        adjustment = adjustment_at_day_91 + (
            adjustment_at_day_0 - adjustment_at_day_91
        ) / 91.0 * (solstice_days - 275)

    return sunrise + timedelta(seconds=-int(round(adjustment * 60.0)))


def season_adjusted_evening_twilight(
    latitude: float, day: int, year: int, sunset: datetime
) -> datetime:
    adjustment_at_day_0 = 75 + ((25.60 / 55.0) * abs(latitude))
    adjustment_at_day_91 = 75 + ((2.050 / 55.0) * abs(latitude))
    adjustment_at_day_137 = 75 - ((9.210 / 55.0) * abs(latitude))
    adjustment_at_day_183 = 75 + ((6.140 / 55.0) * abs(latitude))

    solstice_days = days_since_solstice(day, year, latitude)
    if solstice_days < 91:
        adjustment = (
            adjustment_at_day_0
            + (adjustment_at_day_91 - adjustment_at_day_0) / 91.0 * solstice_days
        )
    elif solstice_days < 137:
        adjustment = adjustment_at_day_91 + (
            adjustment_at_day_137 - adjustment_at_day_91
        ) / 46.0 * (solstice_days - 91)
    elif solstice_days < 183:
        adjustment = adjustment_at_day_137 + (
            adjustment_at_day_183 - adjustment_at_day_137
        ) / 46.0 * (solstice_days - 137)
    elif solstice_days < 229:
        adjustment = adjustment_at_day_183 + (
            adjustment_at_day_137 - adjustment_at_day_183
        ) / 46.0 * (solstice_days - 183)
    elif solstice_days < 275:
        adjustment = adjustment_at_day_137 + (
            adjustment_at_day_91 - adjustment_at_day_137
        ) / 46.0 * (solstice_days - 229)
    else:
        adjustment = adjustment_at_day_91 + (
            adjustment_at_day_0 - adjustment_at_day_91
        ) / 91.0 * (solstice_days - 275)

    return sunset + timedelta(seconds=int(round(adjustment * 60.0)))
