# Name: Somya Kapoor
# Roll Number: RU-25-11441
# Unit: 2
# Question: 2.2
# Program: Functional Data Pipeline & Recursive Toolkit

operations = 0


# Recursive Fibonacci Function
def fibonacci(n):
    global operations
    operations += 1

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial Function
def factorial(n):
    global operations
    operations += 1

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Recursive List Sum
def recursive_sum(numbers):
    global operations
    operations += 1

    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


# Recursive Binary Search
def binary_search(numbers, target, low, high):
    global operations
    operations += 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if numbers[mid] == target:
        return mid

    elif numbers[mid] > target:
        return binary_search(numbers, target, low, mid - 1)

    else:
        return binary_search(numbers, target, mid + 1, high)


# Default Arguments
def student_details(name, course="Python Programming"):
    print("Student Name:", name)
    print("Course:", course)


# Keyword Arguments
def calculate_bill(price, quantity, discount=0):
    total = price * quantity
    final_amount = total - (total * discount / 100)

    return final_amount


# Local and Global Scope
def scope_demo():
    local_variable = 100

    print("Local Variable:", local_variable)
    print("Global Operations:", operations)


# Data Transformation Pipeline
def data_pipeline(numbers):

    print("\nOriginal Data:", numbers)

    # Remove negative numbers
    positive_numbers = list(filter(lambda x: x >= 0, numbers))

    print("After Removing Negative Numbers:", positive_numbers)

    # Extract even numbers
    even_numbers = list(filter(lambda x: x % 2 == 0, positive_numbers))

    print("Even Numbers:", even_numbers)

    # Apply 10% discount
    discounted_values = list(map(lambda x: x * 0.90, positive_numbers))

    print("Values After 10% Discount:", discounted_values)

    # Calculate squares
    squared_values = list(map(lambda x: x ** 2, positive_numbers))

    print("Squared Values:", squared_values)


# Main Menu
while True:

    print("\n" + "=" * 50)
    print("       FUNCTIONAL DATA PIPELINE TOOLKIT")
    print("=" * 50)

    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Scope")
    print("7. Data Transformation Pipeline")
    print("8. Display Total Operations")
    print("9. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        n = int(input("Enter number of terms: "))

        if n <= 0:
            print("Enter a positive number.")

        else:
            print("Fibonacci Sequence:")

            for i in range(n):
                print(fibonacci(i), end=" ")

            print()

    elif choice == "2":

        n = int(input("Enter a number: "))

        if n < 0:
            print("Factorial is not defined for negative numbers.")

        else:
            print("Factorial:", factorial(n))

    elif choice == "3":

        numbers = list(map(int, input(
            "Enter numbers separated by spaces: "
        ).split()))

        print("Sum of List:", recursive_sum(numbers))

    elif choice == "4":

        numbers = list(map(int, input(
            "Enter sorted numbers separated by spaces: "
        ).split()))

        target = int(input("Enter number to search: "))

        if numbers != sorted(numbers):
            print("Please enter numbers in sorted order.")

        else:
            result = binary_search(
                numbers, target, 0, len(numbers) - 1
            )

            if result == -1:
                print("Element not found.")

            else:
                print("Element found at index:", result)

    elif choice == "5":

        name = input("Enter student name: ")

        student_details(name)
        student_details(name, "Artificial Intelligence")

        print("\nKeyword Arguments Example:")

        bill = calculate_bill(
            price=1000,
            quantity=2,
            discount=10
        )

        print("Final Bill Amount:", bill)

    elif choice == "6":

        scope_demo()

    elif choice == "7":

        numbers = list(map(float, input(
            "Enter numbers separated by spaces: "
        ).split()))

        data_pipeline(numbers)

    elif choice == "8":

        print("Total Operations Executed:", operations)

    elif choice == "9":

        print("Exiting Functional Data Pipeline.")
        break

    else:

        print("Invalid choice! Please try again.")