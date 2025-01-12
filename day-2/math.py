"""print("my age: " + str(31))
print(123 + 345)
print(123 - 345)
print(123 * 345)
print(123 / 345)
print(123 // 345)  # floor division - caraful 5/3 => 1.66666 | 5//3 => 1
print(2**3)  # 2^3 = 8

# PEMDAS - Parentheses, Exponents, Multiplication and Division (left-to-right), Addition and Subtraction (left-to-right)
print(3 * 3 + 3 / 3 - 3)  # 3*3+3/3-3 = 9+1-3 = 7
print(3 * (3 + 3) / 3 - 3)  # 3*(3+3)/3-3 = 3*6/3-3 = 6-3 = 3

# Challenge - BMI
height = 1.81
weight = 89

bmi = weight / height**2
print(round(bmi, 2))  # 27.17

# Challenge - Your Life in Weeks
age = 31
years_remaining = 90 - age
days_remaining = years_remaining * 365
weeks_remaining = years_remaining * 52
months_remaining = years_remaining * 12

print(
    f"You have {days_remaining} days, {weeks_remaining} weeks, and {months_remaining} months left."
)"""

# print(6 + 4 / 2 - (1 * 2))

# Challenge - Day 2
print("Welcome to the Tip calculadot.\n")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10, 12, or 15? "))
people = int(input("How many people to split the bill? "))

total = bill + bill * tip / 100
each_person = total / people
print(f"Each person should pay: ${round(each_person, 2)}")

""" Welcome Message:

This line prints a welcome message to the user, introducing the purpose of the program.
Input for Total Bill:

The program prompts the user to enter the total bill amount.
input() function captures the user input as a string.
float() converts the input string to a floating-point number, allowing for decimal values.
Input for Tip Percentage:

The program asks the user to input the desired tip percentage.
input() captures the user input as a string.
int() converts the input string to an integer, ensuring the tip percentage is a whole number.
Input for Number of People:

The program prompts the user to enter the number of people to split the bill.
input() captures the user input as a string.
int() converts the input string to an integer.
Calculate Total Amount:

This line calculates the total amount to be paid, including the tip.
bill * tip / 100 computes the tip amount.
Adding the tip amount to the original bill gives the total amount.
Calculate Amount per Person:

This line calculates the amount each person should pay by dividing the total amount by the number of people.
Print Amount per Person:

This line prints the amount each person should pay.
round(each_person, 2) rounds the amount to two decimal places for currency formatting.
The formatted string f"Each person should pay: ${round(each_person, 2)}" displays the result.
This script demonstrates basic input handling, type conversion, and arithmetic operations in Python, making it a useful example for beginners learning these concepts. """
