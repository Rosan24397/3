def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Main program
num = int(input("Enter a number: "))
print(f"Factorial of {num} is: {factorial(num)}")

import math

# Ask user for input
num = float(input("Enter a number: "))

# Perform calculations using the math module
square_root = math.sqrt(num)
logarithm = math.log(num)  # Natural log (base e)
sine = math.sin(num)       # Input in radians

# Display the results
print(f"Square root: {square_root}")
print(f"Logarithm: {logarithm}")
print(f"Sine: {sine}")
