"""Yield fixed-size batches without building all batches at once.

Expected output: batches: [[1, 2], [3, 4], [5]]
Time: O(n); additional space: O(size) while consuming.
"""

from collections.abc import Iterator, Sequence


def batches(values: Sequence[int], size: int) -> Iterator[list[int]]:
    if size <= 0:
        raise ValueError("size must be positive")
    for start in range(0, len(values), size):
        yield list(values[start : start + size])


if __name__ == "__main__":
    print(f"batches: {list(batches([1, 2, 3, 4, 5], 2))}")
