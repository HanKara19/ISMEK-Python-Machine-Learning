# Module 05 - Standard Library and Exception Handling


# %% 1. Math Module - Factorial

import math

result = math.factorial(6)

print(result)


# %% 2. Math Module - Square Root

import math

result = math.sqrt(65)

print(result)


# %% 3. Importing a Specific Function

from math import factorial

result = factorial(5)

print(result)


# %% 4. Storing a Factorial Result

from math import factorial

result = factorial(5)


# %% 5. Importing Multiple Functions

from math import factorial, sqrt

result = sqrt(5)

print(result)


# %% 6. Wildcard Import

from math import *

result = sqrt(4)

print(result)

# Wildcard imports are generally discouraged.


# %% 7. Multiple Mathematical Operations

from math import *

result1 = sqrt(4)
result2 = factorial(5)
result3 = fabs(-65)

print(result1)
print(result2)
print(result3)


# %% 8. Random Floating-Point Numbers

import random

# Generate 10 random numbers between 0 and 1.

for i in range(10):
    print(random.random())


# %% 9. Random Uniform Numbers

import random

# Generate 10 random floating-point numbers between 1 and 5.

for i in range(10):
    print(random.uniform(1, 5))


# %% 10. Random Integers

import random

# Generate 10 random integers between 1 and 5, inclusive.

for i in range(10):
    print(random.randint(1, 5))


# %% 11. Random Range

import random

# Generate random odd numbers from 1 to 9.

for i in range(10):
    print(random.randrange(1, 10, 2))


# %% 12. Random Choice

import random

colors = [
    "Black",
    "White",
    "Blue",
    "Green",
    "Gray",
    "Orange"
]

# Select one random color.

print(random.choice(colors))


# %% 13. Random Shuffle

import random

colors = [
    "Black",
    "White",
    "Blue",
    "Green",
    "Gray",
    "Orange"
]

# Shuffle the original list in place.

random.shuffle(colors)

print(colors)


# %% 14. Random Sample

import random

colors = [
    "Black",
    "White",
    "Blue",
    "Green",
    "Gray",
    "Orange"
]

# Select three random elements without replacement.

print(random.sample(colors, 3))


# %% 15. Dice Roll Probability Simulation

import random

# Store the frequency of each possible dice outcome.

dice_counts = {
    1: 0,
    2: 0,
    3: 0,
    4: 0,
    5: 0,
    6: 0
}

total_rolls = 100

# Simulate rolling a die 100 times.

for i in range(total_rolls):

    dice = random.randint(1, 6)

    dice_counts[dice] += 1

# Calculate the experimental probability of each outcome.

for dice in dice_counts:

    probability = dice_counts[dice] / total_rolls

    print(f"Experimental probability of rolling {dice}: {probability}")


# %% 16. Double Six Dice Simulation

import random

double_six_count = 0
total_attempts = 0

# Continue until double six has been rolled 10 times.

while True:

    total_attempts += 1

    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    if dice1 == 6 and dice2 == 6:

        double_six_count += 1

    if double_six_count == 10:

        print(
            f"The dice were rolled {total_attempts} times "
            "to obtain double six 10 times."
        )

        break


# %% 17. Unix Timestamp

import time

# Get the number of seconds elapsed since the Unix epoch.

current_timestamp = time.time()

print(current_timestamp)


# %% 18. Measuring Execution Time

import time

start_time = time.time()

numbers = []

# Create a list containing one million integers.

for i in range(1000000):

    numbers.append(i)

end_time = time.time()

elapsed_time = end_time - start_time

print(f"Execution time: {elapsed_time} seconds")


# %% 19. Current Local Date and Time

import time

current_time = time.ctime()

print(current_time)


# %% 20. Converting a Timestamp

import time

# Convert 10000 seconds after the Unix epoch into local time.

formatted_time = time.ctime(10000)

print(formatted_time)

# Display the data type.

print(type(formatted_time))


# %% 21. Local Time Structure

import time

local_time = time.localtime()

print(local_time)


# %% 22. Readable Time Format

import time

formatted_time = time.asctime()

print(formatted_time)


# %% 23. Formatting Day and Month

import time

formatted_time = time.strftime("%d:%b")

print(formatted_time)


# %% 24. Formatting Date and Time

import time

formatted_time = time.strftime("%d:%m:%Y %H:%M:%S")

print(formatted_time)


# %% 25. Pausing Program Execution

import time

print("Program started.")

# Pause the program for three seconds.

time.sleep(3)

print("Program finished.")


# %% 26. Getting Today's Date

from datetime import date

today = date.today()

print(today)
print(type(today))


# %% 27. Accessing Date Components

from datetime import date

today = date.today()

print(today)

print("Day:", today.day)
print("Month:", today.month)
print("Year:", today.year)


# %% 28. Current Date and Time

from datetime import datetime

current_time = datetime.now()

print(current_time)

print("Year:", current_time.year)
print("Month:", current_time.month)
print("Day:", current_time.day)
print("Hour:", current_time.hour)
print("Minute:", current_time.minute)
print("Second:", current_time.second)


# %% 29. Date Arithmetic With timedelta

from datetime import datetime, timedelta

current_time = datetime.now()

# Define a duration.

duration = timedelta(
    days=7,
    hours=5,
    seconds=69
)

# Calculate future and past dates.

future_time = current_time + duration
past_time = current_time - duration

print("Current time:", current_time)
print("Future time:", future_time)
print("Past time:", past_time)


# %% 30. Parsing a Date String

from datetime import datetime

date_text = "27/11/2026"

parsed_date = datetime.strptime(
    date_text,
    "%d/%m/%Y"
)

print(parsed_date)
print(type(parsed_date))


# %% 31. Exercise - Counting Sundays

from datetime import datetime

sunday_count = 0

# Iterate through the years from 1901 to 2000.

for year in range(1901, 2001):

    # Iterate through all twelve months.

    for month in range(1, 13):

        # Check whether the first day is Sunday.

        if datetime(year, month, 1).weekday() == 6:

            sunday_count += 1

print(f"Total months starting on Sunday: {sunday_count}")


# %% 32. Basic Exception Handling

try:

    number = int(input("Enter an integer: "))

    print("Double the entered number:", number * 2)

except ValueError:

    print("Please enter a valid integer.")


# %% 33. Successful Division

a = 51
b = 8

c = a / b

print(a)
print(b)
print(c)


# %% 34. Division by Zero

a = 5
b = 0

# The following statement raises ZeroDivisionError.
# It is commented out to prevent program termination.

# c = a / b


# %% 35. Multiple Exception Handlers

try:

    a = 5
    b = 6

    c = a / b

    x = 4
    d = x

    name = "Ali"
    character = name[1]

except ZeroDivisionError:

    print("The denominator must not be zero.")

except NameError:

    print("The variable has not been defined.")

except IndexError:

    print("The index is out of range.")


# %% 36. General Exception Handler

try:

    a = 5
    b = 0

    c = a / b

    x = 6
    d = x

    name = "Ali"
    character = name[2]

except NameError:

    print("The variable has not been defined.")

except IndexError:

    print("The index is out of range.")

except Exception:

    print("An unexpected error occurred.")


# %% 37. Correct Exception Handler Order

try:

    a = 5
    b = 0

    c = a / b

    x = 6

    # This would raise NameError if reached.

    d = undefined_variable

    name = "Ali"
    character = name[2]

except ZeroDivisionError:

    print("The denominator must not be zero.")

except NameError:

    print("The variable has not been defined.")

except IndexError:

    print("The index is out of range.")

except Exception:

    print("An unexpected error occurred.")

# Specific exceptions should appear before Exception.


# %% 38. Using else and finally

try:

    a = 5
    b = 2

    c = a / b

    x = 6
    d = x

    name = "Ali"
    character = name[2]

except ZeroDivisionError:

    print("The denominator must not be zero.")

except NameError:

    print("The variable has not been defined.")

except IndexError:

    print("The index is out of range.")

except Exception:

    print("An unexpected error occurred.")

else:

    print("The else block is running.")

    print(c)
    print(character)

finally:

    print("The finally block is running.")


# %% 39. Raising a Custom Validation Error

def check_age(age):

    if age < 0 or age > 130:

        raise ValueError(
            "Age must be between 0 and 130."
        )

    return "Adult" if age >= 18 else "Minor"


try:

    print(check_age(-5))

except ValueError as error:

    print("Validation error:", error)


# %% 40. Manually Raising an Exception

try:

    a = 5
    b = 7

    # Manually reject a specific denominator.

    if b == 7:

        raise ValueError(
            "The denominator cannot be 7 in this example."
        )

    c = a / b

    x = 6
    d = x

    name = "Ali"
    character = name[2]

except ValueError as error:

    print(error)

except ZeroDivisionError:

    print("The denominator must not be zero.")

except NameError:

    print("The variable has not been defined.")

except IndexError:

    print("The index is out of range.")

except Exception:

    print("An unexpected error occurred.")

else:

    print("The else block is running.")

    print(c)
    print(character)

finally:

    print("The finally block is running.")


# %% 41. Accessing Exception Objects

try:

    a = 5
    b = 3

    c = a / b

    x = 6
    d = x

    name = "Ali"
    character = name[2]

    numbers = [11, 2, 3]

    # Accessing an invalid index raises IndexError.

    selected_number = numbers[6]

except ZeroDivisionError as error:

    print(error)

except NameError as error:

    print(error)

except IndexError as error:

    print(error)

except Exception as error:

    print(error)

else:

    print("The else block is running.")

    print(c)
    print(character)

finally:

    print("The finally block is running.")
