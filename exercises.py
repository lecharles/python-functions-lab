# Exercise 1: Calculate Area of a Triangle
#
# Write a function named `calculate_area_triangle` that takes the base and height of a triangle and returns the area.
# The area formula is (base * height) / 2.
#
# Examples:
# calculate_area_triangle(10, 5) should return 25.0.
# calculate_area_triangle(7, 3) should return 10.5.
#
# Define your function and call it below.


from itertools import product


def calculate_area_triangle(base, height):
    return (base * height) / 2

print('Exercise 1:', calculate_area_triangle(20, 10))
print('Exercise 1.2:', calculate_area_triangle(10, 5))
print('Exercise 1.3:', calculate_area_triangle(7, 3))

# Exercise 2: Calculate Simple Interest
#
# Write a function named `simple_interest` that takes principal, rate of interest (as a percentage), and time (years).
# Calculate and return the simple interest using the formula (principal * rate * time) / 100.
#
# Examples:
# simple_interest(1000, 5, 2) should return 100.
# simple_interest(1500, 3.5, 5) should return 262.5.
#
# Define your function and call it to see the result.


def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

print('Exercise 2:', simple_interest(1000, 5, 2))
print('Exercise 2.2:', simple_interest(1500, 3.5, 5))

# Exercise 3: Apply a Discount
#
# Write a function named `apply_discount` that takes a product's price and a discount percentage (from 0 to 100).
# Return the new price after applying the discount.
#
# Examples:
# apply_discount(100, 25) should return 75.
# apply_discount(80, 10) should return 72.
#
# Define your function and call it to display the discounted price.


def apply_discount(price, discount):
    return price - (price * discount / 100)

print('Exercise 3: $', apply_discount(100, 25))
print('Exercise 3.2: $', apply_discount(80, 10))

# Exercise 4: Convert Temperature
#
# Write a function called `convert_temperature` that takes a
# temperature and a unit ('C' for Celsius, 'F' for Fahrenheit)
# and converts the temperature to the other unit.
# The formula for converting Celsius to Fahrenheit is (Celsius * 9/5) + 32.
# The formula for converting Fahrenheit to Celsius is (Fahrenheit - 32) * 5/9.
#
# Examples:
# convert_temperature(0, 'C') should return 32.0.
# convert_temperature(32, 'F') should return 0.0.
#
# Define the function and then call it below.


def convert_temperature(temp, unit):
    if unit == 'C':
        return (temp * 9/5) + 32
    elif unit == 'F':
        return (temp - 32) * 5/9
    else:
        return None

print('Exercise 4: Convert 0°C to Fahrenheit:', convert_temperature(0, 'C'))
print('Exercise 4: Convert 32°F to Celsius:', convert_temperature(32, 'F'))
print('Exercise 4: Convert 100°C to Fahrenheit:', convert_temperature(100, 'C'))
print('Exercise 4: Convert 212°F to Celsius:', convert_temperature(212, 'F'))

# Exercise 5: Sum to N
#
# Write a function named `sum_to` that takes a single integer n and returns the sum of all integers from 1 to n.
#
# Examples:
# sum_to(6) should return 21.
# sum_to(10) should return 55.
#
# Define the function and then call it below.



def sum_to(n):
    if n <= 1:
        return n
    return n + sum_to(n - 1)

print('Exercise 5:', sum_to(6))
print('Exercise 5.2:', sum_to(10))
print('Exercise 5.3:', sum_to(100))

# Exercise 6: Find the Largest Number
#
# Write a function named `largest` that takes three integers as arguments and returns the largest of them.
#
# Examples:
# largest(1, 2, 3) should return 3.
# largest(10, 4, 2) should return 10.
#
# Define your function and test it with different inputs.

def largest(a, b, c):
    return max(a, b, c)

print('Exercise 6:', largest(1, 2, 3))
print('Exercise 6.2:', largest(10, 4, 2))
print('Exercise 6.3:', largest(-5, -10, -3))

# Exercise 7: Calculate a Tip
#
# Create a function called `calculate_tip`. It should take the bill amount and the tip percentage (as a whole number).
# The function should return the amount of the tip.
#
# Examples:
# calculate_tip(50, 20) should return 10.
#
# Write your function and test its output below.


def calculate_tip(bill_amount, tip_percentage):
    return (bill_amount * tip_percentage) / 100

print('Exercise 7:', calculate_tip(50, 20))
print('Exercise 7.2:', calculate_tip(100, 15))
print('Exercise 7.3:', calculate_tip(75, 18))

# Exercise 8: Calculate Product of Numbers
#
# Write a function named `product` that takes an arbitrary number of numbers, multiplies them, and returns the product.
# Review your notes on *args for handling an arbitrary number of arguments.
#
# Examples:
# product(-1, 4) should return -4.
# product(2, 5, 5) should return 50.
#
# Define the function and call it with different sets of numbers to test.

# args creates a tuple. arguments passed must be numbers separated by commas.
def product(*args): 
    result = 1
    for num in args:
        result *= num
    return result

print('Exercise 8:', product(2, 5, 5))
print('Exercise 8.2:', product(-1, 4))
print('Exercise 8.3:', product(3, 4, 2, 1))

# Exercise 9: Basic Calculator
#
# Create a function named `basic_calculator` that takes three arguments: 
# two numbers and a string representing an operation ('add', 'subtract', 'multiply', 'divide'). 
# Perform the provided operation on the two numbers. In operations where the order of numbers is important, 
# treat the first parameter as the first operand and the second parameter as the second operand.
#
# Examples:
# basic_calculator(10, 5, 'subtract') should return 5.
# basic_calculator(10, 5, 'add') should return 15.
# basic_calculator(10, 5, 'multiply') should return 50.
# basic_calculator(10, 5, 'divide') should return 2.
#
# Define the function and then call it below.


def basic_calculator(a, b, operation):
    op = operation.strip().lower()
    if op in ("add", "+"):
        return a + b
    elif op in ("subtract", "sub", "-"):
        return a - b
    elif op in ("multiply", "mult", "*"):
        return a * b
    elif op in ("divide", "div", "/"):
        if b == 0:
            return "Cannot divide by zero."
        return a / b
    else:
        return None

print('Exercise 9 Result:', basic_calculator(10, 5, "subtract"))
print('Exercise 9.2:', basic_calculator(10, 5, "+"))
print('Exercise 9.3:', basic_calculator(10, 5, "mult"))
print('Exercise 9.4:', basic_calculator(10, 0, "/"))