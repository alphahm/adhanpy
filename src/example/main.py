from datetime import datetime
from zoneinfo import ZoneInfo
from adhanpy.calculation import CalculationMethod
from adhanpy.PrayerTimes import PrayerTimes


def print_prayer_times(when: datetime, prayer_times: PrayerTimes):
    time_format = "%H:%M"
    print(f"Prayer times for {today.strftime('%A %d %B %Y')}:")
    print(f"Fajr: {prayer_times.fajr.strftime(time_format)}")
    print(f"Sunrise: {prayer_times.sunrise.strftime(time_format)}")
    print(f"Dhuhr: {prayer_times.dhuhr.strftime(time_format)}")
    print(f"Asr: {prayer_times.asr.strftime(time_format)}")
    print(f"Maghrib: {prayer_times.maghrib.strftime(time_format)}")
    print(f"Isha: {prayer_times.isha.strftime(time_format)}")


if __name__ == "__main__":
    coordinates = (51.49799827422162, -0.1358135027951458)

    today = datetime.now()
    london_zone = ZoneInfo("Europe/London")
    prayer_times = PrayerTimes(
        coordinates,
        today,
        CalculationMethod.MOON_SIGHTING_COMMITTEE,
        time_zone=london_zone,
    )

    print_prayer_times(today, prayer_times)
