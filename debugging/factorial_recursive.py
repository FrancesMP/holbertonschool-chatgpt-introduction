#!/usr/bin/python3
import sys

# This function calculates the factorial of a non-negative integer using recursion.
# 
# Parameters:
#   n (int): A non-negative integer for which the factorial is to be computed.
#
# Returns:
#   int: The factorial value of the input number n.
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

# Read the number from command-line argument, convert it to int,
# pass it to the factorial function, and print the result
f = factorial(int(sys.argv[1]))
print(f)
