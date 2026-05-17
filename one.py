#Assignment 1: Write a program that takes a number as input and prints whether it is positive, negative, or zero.

x = int(input("Enter a number: "))

if x > 0:
    print("positive")
elif x < 0:
    print("negative")
else:
    print("zero")

#Question 2: Write a program that takes a user's age as input and prints whether they are a "child" (age<12), "teenager" (age 12-17), "adult" (age 18-64), or "senior" (age 60+).

age = int(input("Enter your age: "))

if age < 12:
    print("child")
elif age < 18:
    print("teenager")
elif age < 65:
    print("adult")
else:
    print("senior")

    #Question 3: Write a program to print the first 10 natural numbers using a for loop.

for i in range(1, 11):
    print(i)

    #Question 4: Create table of 10 and 18 using a for loop.

print("Table of 10:")
for i in range(1, 11):
    print(f"10 x {i} = {10 * i}")

print("Table of 18:")
for i in range(1, 11):
    print(f"18 x {i} = {18 * i}")

    #Question 5: Import the math module and use it to calculate the square root and logarithm of any number.

import math
number = float(input("Enter a number: "))
print(f"Square root of {number} is {math.sqrt(number)}")
print(f"Logarithm of {number} is {math.log(number)}")

#Question 6: Create a custom module with a function to greet a user and import it into another Python file.

def greet(name):
    return f"Hello, {name}!"

