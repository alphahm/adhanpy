import math


def julian_day(
    year: int, month: int, day: int, hours: float = 0.0, minutes: float = 0.0
):
    if minutes != 0.0:
        hours = hours + (minutes / 60.0)

    adjusted_year = year if month > 2 else year - 1
    adjusted_month = month if month > 2 else month + 12
    day_fraction = day + (hours / 24)

    century = math.floor(adjusted_year / 100)
    gregorian_correction = math.floor(2 - century + (century / 4))

    year_term = int(365.25 * (adjusted_year + 4716))
    month_term = int(30.6001 * (adjusted_month + 1))

    return year_term + month_term + day_fraction + gregorian_correction - 1524.5


def julian_century(julian_day_number):
    # Equation from Astronomical Algorithms page 163
    return (julian_day_number - 2451545.0) / 36525
