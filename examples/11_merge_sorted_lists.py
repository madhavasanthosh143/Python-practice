"""Merge two sorted lists using two moving pointers.

Expected output: merged: [1, 2, 3, 4, 6, 8]
Time: O(n + m); space: O(n + m).
"""


def merge_sorted(first: list[int], second: list[int]) -> list[int]:
    merged: list[int] = []
    left = right = 0
    while left < len(first) and right < len(second):
        if first[left] <= second[right]:
            merged.append(first[left])
            left += 1
        else:
            merged.append(second[right])
            right += 1
    merged.extend(first[left:])
    merged.extend(second[right:])
    return merged


if __name__ == "__main__":
    print(f"merged: {merge_sorted([1, 3, 8], [2, 4, 6])}")
