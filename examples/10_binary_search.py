"""Find a target in a sorted list; return its index or -1.

Expected output: index of 7: 3
Time: O(log n); space: O(1).
"""


def binary_search(values: list[int], target: int) -> int:
    left, right = 0, len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


if __name__ == "__main__":
    print(f"index of 7: {binary_search([1, 3, 5, 7, 9], 7)}")
