"""Find the second distinct largest value in one pass.

Expected output: second largest: 7
Time: O(n); space: O(1).
"""


def second_largest(values: list[int]) -> int:
    largest: int | None = None
    second: int | None = None
    for value in values:
        if largest is None or value > largest:
            if value != largest:
                second = largest
            largest = value
        elif value != largest and (second is None or value > second):
            second = value
    if second is None:
        raise ValueError("at least two distinct values are required")
    return second


if __name__ == "__main__":
    print(f"second largest: {second_largest([4, 9, 7, 9, 2])}")
