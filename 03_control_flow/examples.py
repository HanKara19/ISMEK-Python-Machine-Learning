# Module 03 - Control Flow


# %% 1. Basic If-Else Statement

weather = "snowy"

if weather == "snowy":
    print("Take your umbrella")
else:
    print("No problem")


# %% 2. If-Elif-Else Statement

weather = "Snowy"

if weather == "rainy":
    print("Take your umbrella")
elif weather == "snowy":
    print("Take your scarf")
else:
    print("No problem")

# Python is case-sensitive.
# "Snowy" and "snowy" are different strings.


# %% 3. Membership Operator

letters = ["a", "b", "c"]
target_letter = "e"

if target_letter in letters:
    print(f"{target_letter} exists in the list")
else:
    letters.append(target_letter)
    print("Letter added to the list")
    print(letters)


# %% 4. Multiple Conditions

letters = ["a", "b", "c", "e"]
target_letter = "e"

if target_letter in letters and target_letter == letters[0]:
    print(f"{target_letter} exists in the list and is the first element")
elif target_letter in letters:
    print(f"{target_letter} exists in the list")
else:
    letters.append(target_letter)
    print("Letter added to the list")
    print(letters)


# %% 5. Exam Grade Calculator

score = int(input("Enter your exam score (0-100): "))

if score >= 90:
    grade = "AA"
elif score >= 80:
    grade = "BA"
elif score >= 70:
    grade = "BB"
elif score >= 50:
    grade = "CC"
else:
    grade = "FF"

print(f"Your letter grade: {grade}")

# Conditional expression (ternary operator)

status = "Passed" if score >= 50 else "Failed"

print(status)


# %% 6. Nested Conditional Statements

age = 17
has_ticket = True

if has_ticket:
    if age >= 18:
        print("You can enter the cinema.")
    else:
        print("You are too young to enter.")
else:
    print("You must purchase a ticket first.")


# %% 7. Logical Operators

age = 17
has_ticket = True

if has_ticket and age >= 18:
    print("You can enter the cinema.")
elif not has_ticket:
    print("You must purchase a ticket first.")
else:
    print("You are too young to enter.")


# %% 8. Chained Comparisons

temperature = 22

if 18 <= temperature <= 26:
    print("The weather is comfortable.")


# %% 9. Truthy and Falsy Values

name = ""

if not name:
    print("The name cannot be empty!")


# %% 10. Exercise - Positive, Negative or Zero

number = float(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# %% 11. Exercise - Leap Year Checker

year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")


# %% 12. Exercise - Triangle Validity Checker

try:
    a = float(input("Enter the first side: "))
    b = float(input("Enter the second side: "))
    c = float(input("Enter the third side: "))

    if a + b > c and a + c > b and b + c > a:
        print("These sides can form a triangle.")
    else:
        print("These sides cannot form a triangle.")

except ValueError:
    print("Please enter numeric values only.")


# %% 13. Mini Project - User Login System

# Educational example: predefined credentials.

REGISTERED_USERNAME = "admin"
REGISTERED_PASSWORD = "python123"

username = input("Username: ")
password = input("Password: ")

if username == REGISTERED_USERNAME and password == REGISTERED_PASSWORD:
    print("Login successful! Welcome.")

elif username != REGISTERED_USERNAME and password == REGISTERED_PASSWORD:
    print("Incorrect username!")

elif username == REGISTERED_USERNAME and password != REGISTERED_PASSWORD:
    print("Incorrect password!")

else:
    print("Incorrect username and password!")


# %% 14. Mini Project - Cinema Ticket Price Calculator

BASE_PRICE = 120

print("=== CINEMA TICKET SYSTEM ===")

try:
    age = int(input("Enter your age: "))
    session_hour = int(input("Enter the session hour (0-23): "))
    student_answer = input("Are you a student? (y/n): ").strip().lower()

    # Input validation

    if age < 0 or age > 120:
        print("Invalid age.")

    elif session_hour < 0 or session_hour > 23:
        print("Invalid session hour.")

    elif student_answer not in ("y", "n"):
        print("Please enter y or n.")

    else:
        is_student = student_answer == "y"

        # Determine the discount category

        if age < 12:
            discount_rate = 0.50
            category = "Child"

        elif age > 65:
            discount_rate = 0.40
            category = "Senior"

        elif is_student:
            discount_rate = 0.25
            category = "Student"

        else:
            discount_rate = 0.0
            category = "Regular"

        # Calculate the ticket price

        price = BASE_PRICE * (1 - discount_rate)

        # Apply the additional matinee discount

        if session_hour < 12:
            price *= 0.90
            matinee_message = "Matinee discount applied."
        else:
            matinee_message = "No matinee discount."

        # Display the result

        print("-" * 30)
        print(f"Category: {category}")
        print(f"Session: {session_hour}:00 ({matinee_message})")
        print(f"Total price: {price:.2f} TL")

except ValueError:
    print("Please enter valid numeric values.")


# %% 15. For Loop - Iterating Over a List

fruits = ["apple", "pear", "banana"]

for fruit in fruits:
    print("Fruit name:", fruit)


# %% 16. For Loop - Iterating Over a String

for character in "Python":
    print(character, end=" ")

print()


# %% 17. For Loop - Using a Counter

fruits = ["apple", "pear", "banana"]
fruit_count = 0

for fruit in fruits:
    fruit_count += 1
    print(f"{fruit_count}. Fruit: {fruit}")


# %% 18. For Loop - Calculating Squares

for number in range(1, 6):
    square = number ** 2
    print(f"The square of {number} is {square}")


# %% 19. Dictionary Items

user = {
    "first_name": "Şevval",
    "last_name": "Mıkçı"
}

print(user.items())


# %% 20. Iterating Over a Dictionary

user = {
    "first_name": "Şevval",
    "last_name": "Mıkçı"
}

for key, value in user.items():
    print(f"Key: {key}, Value: {value}")


# %% 21. Break Statement

print("--- Break Example ---")

for number in range(1, 10):

    if number == 5:
        break

    print(number)


# %% 22. Continue Statement

print("--- Continue Example ---")

for number in range(1, 6):

    if number == 3:
        continue

    print(number)


# %% 23. While Loop - Counter

counter = 1

while counter <= 3:
    print(f"Iteration {counter}")
    counter += 1


# %% 24. While Loop - Factorial Calculation

number = 6
result = 1

while number > 0:
    result = result * number
    number -= 1

print(result)


# %% 25. While Loop - Password Verification

password = ""

while password != "1234":

    password = input("Enter the four-digit password: ")

    if password != "1234":
        print("Incorrect password. Try again.")

print("Correct password! Login successful.")


# %% 26. Combining Break and Continue

for i in range(1, 11):

    if i == 5:
        continue

    if i == 8:
        break

    print("Current number:", i)


# %% 27. Pass Statement

for number in range(5):
    pass

# The pass statement performs no operation.
# It can be used as a temporary placeholder.


# %% 28. Factorial Calculation Using While

number = 6
result = 1

while number > 0:
    result *= number
    number -= 1

print(result)


# %% 29. Exercise - Printing Even Numbers

n = int(input("Enter the value of n: "))

for number in range(2, n + 1, 2):
    print(number)


# %% 30. Exercise - Factorial Calculator

number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Factorial is not defined for negative integers.")

else:
    factorial = 1

    for multiplier in range(2, number + 1):
        factorial *= multiplier

    print(f"{number}! = {factorial}")


# %% 31. Exercise - Prime Number Checker (Basic Method)

number = int(input("Enter a number: "))

if number < 2:
    print("Not a prime number.")

else:
    for i in range(2, number):

        if number % i == 0:
            print("Not a prime number.")
            break

    else:
        print("Prime number.")


# %% 32. Exercise - Prime Number Checker (Optimized Method)

number = int(input("Enter a number: "))

is_prime = number > 1

if is_prime:

    # Checking divisors up to the square root is sufficient.

    for divisor in range(2, int(number ** 0.5) + 1):

        if number % divisor == 0:
            is_prime = False
            break

print(f"Is {number} a prime number? {is_prime}")


# %% 33. Exercise - FizzBuzz

for i in range(1, 51):

    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")

    elif i % 3 == 0:
        print("Fizz")

    elif i % 5 == 0:
        print("Buzz")

    else:
        print(i)


# %% 34. Mini Project - Number Guessing Game

import random

MAX_ATTEMPTS = 7
LOWER_BOUND = 1
UPPER_BOUND = 100

# Generate a random secret number.

secret_number = random.randint(LOWER_BOUND, UPPER_BOUND)

print("=" * 40)
print(f"I have selected a number between {LOWER_BOUND} and {UPPER_BOUND}.")
print(f"You have {MAX_ATTEMPTS} attempts to guess it!")
print("=" * 40)

has_won = False

for attempt in range(1, MAX_ATTEMPTS + 1):

    remaining_attempts = MAX_ATTEMPTS - attempt + 1

    # Invalid numeric input does not consume an attempt.

    while True:

        try:
            guess = int(input(f"[{remaining_attempts} attempts left] Your guess: "))
            break

        except ValueError:
            print("Please enter an integer!")

    # Check the player's guess.

    if guess == secret_number:

        print(f"Congratulations! You guessed the number in {attempt} attempt(s)!")
        has_won = True
        break

    elif guess < secret_number:
        print("Try a HIGHER number.")

    else:
        print("Try a LOWER number.")

# Display the result.

if not has_won:
    print(f"You ran out of attempts! The secret number was {secret_number}.")

print("Thank you for playing!")
