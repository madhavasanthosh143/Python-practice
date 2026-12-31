"""Remove duplicates while preserving the original order.

Expected output: unique: [3, 1, 2]
Time: O(n) average; space: O(n).
"""


def remove_duplicates(values: list[int]) -> list[int]:
    seen: set[int] = set()
    unique: list[int] = []
    for value in values:
        if value not in seen:
            seen.add(value)
            unique.append(value)
    return unique


if __name__ == "__main__":
    print(f"unique: {remove_duplicates([3, 1, 3, 2, 1])}")
