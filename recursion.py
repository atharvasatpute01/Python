# Recursion:
# Recursion occurs when a function calls itself.


# Example 1 - Factorial
# Factorial of 5:

# 5! = 5 * 4 * 3 * 2 * 1 = 120

def factorial(number):
    
    if number == 1:
        return 1

    return number * factorial(number - 1)


print(factorial(5))


# Two important concepts:
# - Base condition: Stops the recursion.
# - Recursive call: Calls the same function with a smaller problem.
# Without a base condition, recursion may continue until Python raises a RecursionError.


# A safer factorial implementation:

def factorial(number):

    if number < 0:
        raise ValueError("Number cannot be negative")

    if number in (0, 1):
        return 1

    return number * factorial(number - 1)

print(factorial(5))
print(factorial(0))


# Industry note: Recursion is useful for tree traversal, directory structures and divide-and-conquer algorithms. For simple large-scale counting tasks, iterative solutions are often more efficient.