"""
Task 2: Using the Math Module for Calculations
 
Problem Statement: Write a Python program that:
1.   Asks the user for a number as input.
2.   Uses the math module to calculate the:
o   Square root of the number
o   Natural logarithm (log base e) of the number
o   Sine of the number (in radians)
3.   Displays the calculated results.


"""

import math

def sqaure_root(n):
    return math.sqrt(n)
def log_base(n, e):
    return math.log(n, e)
def sinc_number(n):
    if n == 0:
        return 1
    else:
        return math.sin(n)

n = int(input("Enter a number: "))
e = 2.71828
print(f"Square root: {sqaure_root(n)}")
print(f"Logarithm: {log_base(n, e)}")
print(f"Sine: {sinc_number(n)}")
