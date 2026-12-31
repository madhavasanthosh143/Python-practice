"""Use a comprehension to square even values.

Expected output: squares of evens: [4, 16, 36]
Time: O(n); space: O(n) for output.
"""


def square_evens(values: list[int]) -> list[int]:
    return [value * value for value in values if value % 2 == 0]


if __name__ == "__main__":
    print(f"squares of evens: {square_evens([1, 2, 3, 4, 5, 6])}")
