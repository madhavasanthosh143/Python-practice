"""Determine primality by testing divisors up to the square root.

Expected output: 29 is prime: True
Time: O(sqrt(n)); space: O(1).
"""


def is_prime(number: int) -> bool:
    if number < 2:
        return False
    # A composite number has at least one factor no greater than sqrt(number).
    for divisor in range(2, int(number**0.5) + 1):
        if number % divisor == 0:
            return False
    return True


if __name__ == "__main__":
    print(f"29 is prime: {is_prime(29)}")
