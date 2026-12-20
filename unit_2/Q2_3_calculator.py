# Name: Somya Kapoor
# Roll Number: RU-25-11441
# Unit: 2
# Question: 2.3
# Program: Fault-Tolerant Scientific Calculator & Logger

import math

# Custom Exception
class NegativeSqrtError(Exception):
    pass

# Store calculation history
history = []

# Scientific Calculator Function
def calculator():

    print("\n========== SCIENTIFIC CALCULATOR ==========")

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")

    choice = input("\nEnter your choice: ")

    result = None
    expression = ""

    try:

        if choice in ["1", "2", "3", "4", "5"]:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":

                result = a + b
                expression = f"{a} + {b}"

            elif choice == "2":

                result = a - b
                expression = f"{a} - {b}"

            elif choice == "3":

                result = a * b
                expression = f"{a} * {b}"

            elif choice == "4":

                result = a / b
                expression = f"{a} / {b}"

            elif choice == "5":

                result = a ** b
                expression = f"{a} ** {b}"

        elif choice == "6":

            a = float(input("Enter a number: "))

            if a < 0:
                raise NegativeSqrtError(
                    "Square root of a negative number is not allowed."
                )

            result = math.sqrt(a)
            expression = f"sqrt({a})"

        elif choice == "7":

            a = float(input("Enter a number: "))

            result = math.log(a)
            expression = f"log({a})"

        elif choice == "8":

            a = float(input("Enter angle in degrees: "))

            result = math.sin(math.radians(a))
            expression = f"sin({a})"

        elif choice == "9":

            a = float(input("Enter angle in degrees: "))

            result = math.cos(math.radians(a))
            expression = f"cos({a})"

        elif choice == "10":

            a = float(input("Enter angle in degrees: "))

            if math.isclose(a % 180, 90, abs_tol=1e-10):
                raise ValueError(
                    "Tangent is undefined for this angle."
                )

            result = math.tan(math.radians(a))
            expression = f"tan({a})"

        else:

            print("Invalid operation selected.")
            return

    except ValueError as e:

        print("Value Error:", e)

    except ZeroDivisionError:

        print("Error: Division by zero is not allowed.")

    except OverflowError:

        print("Error: Result is too large to calculate.")

    except NegativeSqrtError as e:

        print("Custom Error:", e)

    else:

        print("\nCalculation Successful!")
        print("Expression:", expression)
        print("Result:", result)

        # Store only valid calculations
        history.append((expression, result))

    finally:

        print("\nAudit Status: Calculation attempt completed.")
        print("============================================")


# Main Program
while True:

    print("\n========== MAIN MENU ==========")

    print("1. Perform Calculation")
    print("2. View Calculation History")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        calculator()

    elif choice == "2":

        print("\n========== CALCULATION HISTORY ==========")

        if len(history) == 0:

            print("No valid calculations found.")

        else:

            for i, item in enumerate(history, start=1):

                expression, result = item

                print(f"{i}. {expression} = {result}")

    elif choice == "3":

        print("\nThank you for using Scientific Calculator!")
        break

    else:

        print("Invalid choice! Please try again.")