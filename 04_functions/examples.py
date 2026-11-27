# Module 04 - Functions


# %% 1. Repetitive Code

print("Operation successful.")
print("Operation successful.")
print("Operation successful.")
print("Operation successful.")
print("Operation successful.")
print("Operation successful.")
print("Operation successful.")


# %% 2. DRY Principle

def show_message():
    print("Operation successful.")


show_message()
show_message()
show_message()
show_message()
show_message()
show_message()


# %% 3. Function Without Parameters

def greet():
    print("Hello")


greet()


# %% 4. Missing Required Argument

def greet(name):
    print("Hello " + name)


# Calling the function without an argument raises TypeError.
# greet()


# %% 5. Function With a Parameter

def greet(name):
    print("Hello " + name)


greet("Şevval")


# %% 6. Addition Function

def add(x, y):
    print(f"x + y = {x + y}")


add(3, 6)


# %% 7. Multiplication Function

def multiply(x, y):
    print(f"x * y = {x * y}")


multiply(3, 6)


# %% 8. Rectangle Area and Local Variables

def rectangle_area(width, height):
    area = width * height
    return area


print(rectangle_area(5, 3))


# %% 9. Incorrect Argument Data Type

def convert_to_uppercase(text):
    text = text.upper()
    print(text)


# Integers do not have an upper() method.
# The following call raises AttributeError.
# convert_to_uppercase(123)


# %% 10. String Transformation

def convert_to_uppercase(text):
    text = text.upper()
    print(text)


convert_to_uppercase("şevval")


# %% 11. Multiple Parameters

def greet(message, name):
    print(f"{message} {name}.")


greet("Hello", "Şevval")


# %% 12. Default Parameters

def greet(message, name="Angnim"):
    print(f"{message} {name}.")


greet("Hello")
greet("Hello", "Ahmet")


# %% 13. Discount Calculator

def apply_discount(price, percentage=20):
    discount_amount = price * (percentage / 100)
    discounted_price = price - discount_amount

    print(f"Discounted price: {discounted_price}")


apply_discount(50)
apply_discount(50, 10)


# %% 14. Function Without Return

def add(x, y):
    print(x + y)


add(3, 8)


# %% 15. Understanding None

def add(x, y):
    print(x + y)


result = add(3, 8)

# Functions without an explicit return statement return None.

print(result)


# %% 16. Function With Return

def add(x, y):
    print(x + y)
    return x + y


result = add(3, 8)

print(result)


# %% 17. Calculate Average

def calculate_average(x, y):
    return (x + y) / 2


calculate_average(3, 7)

print(calculate_average(3, 7))

# The data type of the function itself.

print(type(calculate_average))

# The data type of the returned result.

print(type(calculate_average(3, 7)))


# %% 18. Returning an Uppercase String

def convert_to_uppercase(text):
    return text.upper()


result = convert_to_uppercase("AsDfC")

print(result)


# %% 19. Splitting Strings

# The split() method separates a string into list elements.

print("Şevval Mıkçı".split())


# %% 20. Returning Multiple Values

def split_full_name(full_name):
    first_name = full_name.split()[0]
    last_name = full_name.split()[1]

    return first_name, last_name


result = split_full_name("şevval mıkçı")

print(result)


# %% 21. Tuple Unpacking

first_name, last_name = split_full_name("şevval mıkçı")

print("First name:", first_name)
print("Last name:", last_name)


# %% 22. Positional and Keyword Arguments

def greet(name, city):
    print(f"Hello {name}, you are connecting from {city}.")


# Positional arguments

greet("Zeynep", "Izmir")

# Keyword arguments

greet(city="Ankara", name="Kerem")


# %% 23. Variable-Length Positional Arguments (*args)

def calculate_average(*numbers):
    print("Received tuple:", numbers)

    if not numbers:
        return 0

    return sum(numbers) / len(numbers)


print("Average 1:", calculate_average(80, 90))
print("Average 2:", calculate_average())
print("Average 3:", calculate_average(70, 85, 95, 100))


# %% 24. Variable-Length Keyword Arguments (**kwargs)

def create_profile(username, **details):
    print(f"User: {username}")

    print("Received kwargs dictionary:", details)

    for key, value in details.items():
        print(f"  - {key}: {value}")


create_profile(
    "sevval_dev",
    role="Instructor",
    city="Istanbul",
    active=True
)


# %% 25. Lambda Functions

# Single-parameter lambda function

square = lambda x: x ** 2

# Multiple-parameter lambda function

add = lambda a, b: a + b

# Conditional lambda function

label = lambda score: "Passed" if score >= 60 else "Failed"


print("Square (7):", square(7))
print("Sum (4, 9):", add(4, 9))
print("Status (72):", label(72))


# %% 26. Lambda With sorted()

students = [
    ("Zeynep", 88),
    ("Ahmet", 64),
    ("Mehmet", 95),
    ("Elif", 76)
]

# Sort students by score in ascending order.

ascending_scores = sorted(
    students,
    key=lambda record: record[1]
)

# Sort students by score in descending order.

descending_scores = sorted(
    students,
    key=lambda record: record[1],
    reverse=True
)

print("Ascending:", ascending_scores)
print("Descending:", descending_scores)


# %% 27. Lambda With map()

original_prices = [100, 250, 400, 80]

# Add an illustrative 18% VAT rate to each price.

prices_with_vat = list(
    map(
        lambda price: round(price * 1.18, 2),
        original_prices
    )
)

print("Prices including VAT:", prices_with_vat)


# %% 28. Lambda With filter()

numbers = [12, 5, 28, 3, 45, 18, 7]

# Select even numbers greater than 15.

filtered_numbers = list(
    filter(
        lambda number: number > 15 and number % 2 == 0,
        numbers
    )
)

print("Even numbers greater than 15:", filtered_numbers)


# %% 29. Exercise 1 - Even Number Checker

def is_even(number):
    # The comparison directly returns a Boolean value.

    return number % 2 == 0


print(is_even(10))
print(is_even(7))


# %% 30. Exercise 2 - Prime Number Checker

def is_prime(number):

    if number < 2:
        return False

    for divisor in range(2, number):

        if number % divisor == 0:
            return False

    return True


# Select prime numbers using filter().

prime_numbers = list(
    filter(is_prime, range(1, 51))
)

print("Prime numbers from 1 to 50:", prime_numbers)

# Alternative solution using list comprehension.

print([
    number
    for number in range(1, 51)
    if is_prime(number)
])


# %% 31. Exercise 3 - Finding the Largest Number

def find_largest(*numbers):

    if not numbers:
        return None

    largest = numbers[0]

    for number in numbers[1:]:

        if number > largest:
            largest = number

    return largest


print(find_largest(3, 9, 2))
print(find_largest())


# %% 32. Exercise 4 - Employee Salary Filtering and Sorting

def high_salary_employees(employees, threshold=0):

    # Filter employees whose salaries exceed the threshold.

    eligible_employees = filter(
        lambda employee: employee["salary"] > threshold,
        employees
    )

    # Sort employees by salary in descending order.

    return sorted(
        eligible_employees,
        key=lambda employee: employee["salary"],
        reverse=True
    )


employees = [
    {"name": "Ali", "salary": 5000},
    {"name": "Ayşe", "salary": 8000},
    {"name": "Can", "salary": 3000}
]

print(
    high_salary_employees(employees, threshold=4000)
)
