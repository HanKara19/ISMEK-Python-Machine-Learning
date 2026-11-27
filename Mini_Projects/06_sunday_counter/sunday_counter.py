# Mini Project - Sunday Counter
#
# Count the months that started on a Sunday
# between 1901 and 2000.

from datetime import datetime

START_YEAR = 1901
END_YEAR = 2000

sunday_count = 0

print("=== SUNDAY COUNTER ===")

# Iterate through years and months.

for year in range(START_YEAR, END_YEAR + 1):

    for month in range(1, 13):

        first_day = datetime(year, month, 1)

        # Sunday is represented by 6.

        if first_day.weekday() == 6:

            sunday_count += 1

            print(first_day.strftime("%d %B %Y - %A"))

# Display the final result.

print("-" * 40)
print(f"Start year: {START_YEAR}")
print(f"End year: {END_YEAR}")
print(f"Total months starting on Sunday: {sunday_count}")
