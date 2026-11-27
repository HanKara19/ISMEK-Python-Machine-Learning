# Mini Project - Functional Calculator
#
# A modular, menu-driven calculator with calculation history.
# Each mathematical operation is implemented as a separate function.


# Addition

def add(a, b):
    return a + b


# Subtraction

def subtract(a, b):
    return a - b


# Multiplication

def multiply(a, b):
    return a * b


# Division

def divide(a, b):

    # Prevent division by zero.

    if b == 0:
        return None

    return a / b


# Exponentiation

def power(a, b):
    return a ** b


# Operation dictionary
#
# Each menu option is mapped to an operation symbol
# and its corresponding function.

OPERATIONS = {
    "1": ("+", add),
    "2": ("-", subtract),
    "3": ("*", multiply),
    "4": ("/", divide),
    "5": ("**", power)
}


# Numeric input function

def get_number(message):
    """Request a number from the user and return it as a float."""

    return float(input(message))


# Display the calculator menu

def show_menu():

    print("\n=== FUNCTIONAL CALCULATOR ===")

    for key, (symbol, _) in OPERATIONS.items():
        print(f"{key}. {symbol}")

    print("6. Show calculation history")
    print("0. Exit")


# Main program

def main():

    history = []

    while True:

        show_menu()

        choice = input("Select an option: ").strip()

        # Exit the calculator.

        if choice == "0":

            print("Calculator closed.")
            break

        # Display calculation history.

        elif choice == "6":

            if not history:

                print("No calculations have been performed yet.")

            else:

                print("\n--- Calculation History ---")

                for record in history:
                    print(record)

        # Perform the selected operation.

        elif choice in OPERATIONS:

            symbol, operation = OPERATIONS[choice]

            try:

                a = get_number("First number: ")
                b = get_number("Second number: ")

                # Dynamically call the selected function.

                result = operation(a, b)

                if result is None:

                    print("Error: Division by zero is not allowed.")

                else:

                    record = f"{a} {symbol} {b} = {result}"

                    print(record)

                    # Store successful calculations.

                    history.append(record)

            except ValueError:

                print("Error: Please enter valid numeric values.")

            except (ZeroDivisionError, OverflowError):

                print("Error: The calculation could not be completed.")

        else:

            print("Invalid menu option.")


# Run the program only when this file is executed directly.

if __name__ == "__main__":
    main()
