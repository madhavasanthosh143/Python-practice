"""Find two indices whose values add to target.

Expected output: indices: (0, 1)
Time: O(n) average; space: O(n).
"""


def two_sum(numbers: list[int], target: int) -> tuple[int, int] | None:
    # Store previously seen values so each complement lookup is O(1) on average.
    seen: dict[int, int] = {}
    for index, value in enumerate(numbers):
        complement = target - value
        if complement in seen:
            return seen[complement], index
        seen[value] = index
    return None


if __name__ == "__main__":
    print(f"indices: {two_sum([2, 7, 11, 15], 9)}")
