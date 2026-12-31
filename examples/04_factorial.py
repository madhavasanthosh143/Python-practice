"""Compute factorial using an iterative accumulator.

Expected output: 5! = 120
Time: O(n); space: O(1).
"""


def factorial(number: int) -> int:
    if number < 0:
        raise ValueError("factorial is undefined for negative integers")
    result = 1
    for factor in range(2, number + 1):
        result *= factor
    return result


if __name__ == "__main__":
    print(f"5! = {factorial(5)}")
