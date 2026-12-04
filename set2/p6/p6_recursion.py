# Name: Jim Mark Montemayor
# Section: IV-BSIT C
# Activity: P6 - Recursion Toolkit


# Base case: 0! and 1! are both 1. Recursive call: factorial(n - 1).
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base cases: F(0) = 0 and F(1) = 1.
# Recursive calls: fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: the sum is 0 when n is 0. Recursive call: sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base cases: an empty list is False and a match at the front is True.
# Recursive call: search(items[1:], target) checks the remaining items.
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)
