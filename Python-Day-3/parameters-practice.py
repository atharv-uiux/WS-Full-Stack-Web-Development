# Practice programs (Functions 1 to 8) in Python
import math
# 1. Function to add two numbers.
def add_numbers(a, b):
    return a + b


# 2. Function to subtract two numbers.
def subtract_numbers(a, b):
    return a - b


# 3. Function to calculate the area of a rectangle.
def area_of_rectangle(length, width):
    return length * width


# 4. Function to calculate the area of a circle.
def area_of_circle(radius):
    return math.pi * (radius ** 2)


# 5. Function to calculate simple interest.
def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100


# 6. Function to calculate the average of three numbers.
def average_of_three(a, b, c):
    return (a + b + c) / 3


# 7. Function to display employee details.
def display_employee_details(emp_id, name, role, salary):
    print(f"ID: {emp_id} | Name: {name} | Role: {role} | Salary: {salary}")


# 8. Function to print the multiplication table of a given number.
def print_multiplication_table(n, upto=10):
    for i in range(1, upto + 1):
        print(f"{n} x {i} = {n * i}")


if __name__ == "__main__":
    print("1. Add:", add_numbers(12, 8))
    print("2. Subtract:", subtract_numbers(20, 7))
    print("3. Rectangle Area:", area_of_rectangle(10, 5))
    print("4. Circle Area:", round(area_of_circle(7), 2))
    print("5. Simple Interest:", simple_interest(10000, 6.5, 2))
    print("6. Average of 3:", average_of_three(10, 20, 30))
    print("7. Employee Details:")
    display_employee_details(101, "Atharv Dange", "Software Developer", 65000)
    print("8. Table of 7:")
    print_multiplication_table(7)