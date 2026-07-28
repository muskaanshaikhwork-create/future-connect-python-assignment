"""
Future Connect Python Assignment

Author: Muskaan Shaikh
Language: Python 3

Description:
This project contains six beginner Python programming activities
completed as part of the Future Connect programme.

Activities:
1. FizzBuzz
2. Swap Case
3. Swap Numbers
4. Fibonacci Series
5. Number Guessing Game
6. Basic Calculator
"""
# ==========================================
# Activity 1: FizzBuzz
# ==========================================

# Problem Statement:
# Write a Python program that prints:
# - "Fizz" for numbers divisible by 3
# - "Buzz" for numbers divisible by 5
# - "FizzBuzz" for numbers divisible by both
# for numbers from 1 to 100.

# Loop through numbers from 1 to 100
for number in range(1, 101):

    # Check if the number is divisible by both 3 and 5
    if number % 15 == 0:
        print("FizzBuzz")

    # Check if divisible by 3
    elif number % 3 == 0:
        print("Fizz")

    # Check if divisible by 5
    elif number % 5 == 0:
        print("Buzz")

    # Otherwise print the number
    else:
        print(number)

# ==========================================
# Activity 2: Swap Case
# ==========================================

# Problem Statement:
# Write a Python program to convert uppercase letters to lowercase
# and lowercase letters to uppercase.

# Get input from the user
text = input("Enter a word or sentence: ")

# Convert uppercase to lowercase and vice versa
swapped_text = text.swapcase()

# Display the result
print("\nOriginal Text :", text)
print("Swapped Text  :", swapped_text)

#Activity 3: Swap Numbers
 #Problem Statement:
    #Swap the numbers with and without the 3rd Variable.
 #Questions:
    #How you will create and store the value in 3rd variable?
    #How you will do it without the 3rd Variable?

# ==========================================
# Activity 3: Swap Numbers
# ==========================================

# Problem Statement:
# Write a Python program to swap two numbers
# using a third variable and without using a third variable.

# Get numbers from the user
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

print("\nBefore Swapping:")
print("First Number :", a)
print("Second Number:", b)

# -------------------------------
# Swapping using a third variable
# -------------------------------

temp = a
a = b
b = temp

print("\nAfter Swapping (Using Third Variable):")
print("First Number :", a)
print("Second Number:", b)

# Reset the values
a = int(input("\nEnter the first number again: "))
b = int(input("Enter the second number again: "))

print("\nBefore Swapping:")
print("First Number :", a)
print("Second Number:", b)

# Swap without a third variable
a, b = b, a

print("\nAfter Swapping (Without Third Variable):")
print("First Number :", a)
print("Second Number:", b)

# ==========================================
# Activity 4: Fibonacci Series
# ==========================================

# Problem Statement:
# Write a Python program to generate the Fibonacci series
# based on the number of terms entered by the user.

num = int(input("Enter the number of terms: "))

if num <= 0:
    print("Please enter a positive number.")

elif num == 1:
    print("\nFibonacci Series:")
    print(0)

else:
    a = 0
    b = 1

    print("\nFibonacci Series:")

    for i in range(num):
        print(a, end=" ")

        c = a + b
        a = b
        b = c

# ==========================================
# Activity 5: Number Guessing Game
# ==========================================

# Problem Statement:
# Create a Python game where the user has to guess
# a randomly generated number between 1 and 100.

import random

random_number = random.randint(1, 100)
attempts = 5

print("\n===================================")
print(" Welcome to the Number Guessing Game")
print("===================================")
print("I have selected a number between 1 and 100.")
print("You have", attempts, "attempts to guess it.\n")

while attempts > 0:

    guess = int(input("Enter your guess: "))

    if guess == random_number:
        print("\n YOU WON!")
        break

    elif guess < random_number:
        print("Too Low!")

    else:
        print("Too High!")

    attempts -= 1
    print("Attempts Left:", attempts)
    print()

if attempts == 0:
    print("\n YOU LOST!")
    print("The correct number was:", random_number)

# ==========================================
# Activity 6: Basic Calculator
# ==========================================

# Problem Statement:
# Create a basic calculator that performs
# Addition, Subtraction, Multiplication and Division.

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero is not allowed."
    return x / y

while True:

    print("\n========================")
    print("    BASIC CALCULATOR")
    print("========================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "5":
        print("\nThank you for using the calculator!")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice! Please try again.")
        continue

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
        print("Result =", add(num1, num2))

    elif choice == "2":
        print("Result =", subtract(num1, num2))

    elif choice == "3":
        print("Result =", multiply(num1, num2))

    elif choice == "4":
        print("Result =", divide(num1, num2))
