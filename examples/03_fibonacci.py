"""Generate the first n Fibonacci numbers iteratively.

Expected output: first 7: [0, 1, 1, 2, 3, 5, 8]
Time: O(n); space: O(n) for the returned list.
"""


def fibonacci(count: int) -> list[int]:
    if count < 0:
        raise ValueError("count must be non-negative")
    sequence: list[int] = []
    first, second = 0, 1
    for _ in range(count):
        sequence.append(first)
        first, second = second, first + second
    return sequence


if __name__ == "__main__":
    print(f"first 7: {fibonacci(7)}")
