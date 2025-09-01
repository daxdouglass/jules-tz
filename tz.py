import datetime
import zoneinfo

# A selection of major timezones
timezones = [
    "Pacific/Auckland",
    "Australia/Sydney",
    "Asia/Tokyo",
    "Asia/Kolkata",
    "Asia/Dubai",
    "Europe/Moscow",
    "Europe/Paris",
    "Europe/London",
    "America/Sao_Paulo",
    "America/New_York",
    "America/Chicago",
    "America/Denver",
    "America/Los_Angeles",
    "America/Anchorage",
    "Pacific/Honolulu",
]

print(f"{'Timezone':<25} | {'Current Time':<25}")
print("-" * 55)

for tz_name in timezones:
    try:
        tz = zoneinfo.ZoneInfo(tz_name)
        current_time = datetime.datetime.now(tz)
        # Format the time to be more readable
        formatted_time = current_time.strftime('%Y-%m-%d %H:%M:%S')
        print(f"{tz_name:<25} | {formatted_time:<25}")
    except zoneinfo.ZoneInfoNotFoundError:
        print(f"Timezone '{tz_name}' not found.")
