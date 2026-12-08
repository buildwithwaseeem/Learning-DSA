import sys


def factorial(n):
    """Recursive factorial: n! = n * (n-1)!, with 0! = 1."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0:                      # base case
        return 1
    return n * factorial(n - 1)     # recursive case


def factorial_iterative(n):
    """Same result using a loop (no call stack growth)."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_trace(n, depth=0):
    """Prints every call and return so you can SEE the call stack."""
    indent = "    " * depth
    print(f"{indent}factorial({n}) called")
    if n == 0:
        print(f"{indent}base case -> returns 1")
        return 1
    result = n * factorial_trace(n - 1, depth + 1)
    print(f"{indent}factorial({n}) returns {n} * factorial({n - 1}) = {result}")
    return result


# ---------- more examples of the same pattern ----------
def sum_of_digits(n):
    n = abs(n)
    if n < 10:
        return n
    return n % 10 + sum_of_digits(n // 10)


def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)


def reverse_string(s):
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]


def fib(n, memo=None):
    """Fibonacci with memoization (without memo it is O(2^n))."""
    if memo is None:
        memo = {}
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib(n - 1, memo) + fib(n - 2, memo)
    return memo[n]


if __name__ == "__main__":
    print(factorial(5))      # 120
    print(factorial(0))      # 1
    factorial_trace(3)