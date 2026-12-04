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


def ask_number(maximum):
    while True:
        try:
            number = int(input(f"Enter n (0-{maximum}): "))
        except ValueError:
            print("Please enter a whole number.")
        else:
            if 0 <= number <= maximum:
                return number
            print(f"Please enter a number from 0 to {maximum}.")


def main():
    print("=== Recursion Toolkit ===")
    while True:
        print("\n1. Factorial | 2. Fibonacci | 3. Sum | 4. Search | 5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            n = ask_number(100)
            print(f"Factorial of {n}: {factorial(n)}")
        elif choice == "2":
            n = ask_number(25)
            terms = ", ".join(str(fibonacci(index)) for index in range(n))
            print(f"Fibonacci F({n}): {fibonacci(n)}")
            print(f"First {n} terms from F(0): {terms or '(none)'}")
        elif choice == "3":
            n = ask_number(100)
            print(f"Sum from 1 to {n}: {sum_numbers(n)}")
        elif choice == "4":
            items = input("Enter items separated by spaces: ").split()
            if len(items) > 100:
                print("Please enter at most 100 items.")
                continue
            target = input("Enter the item to find: ").strip()
            print(f"Search for {target!r}: {search(items, target)}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1 to 5.")


if __name__ == "__main__":
    main()
