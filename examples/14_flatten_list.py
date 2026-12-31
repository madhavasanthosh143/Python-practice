"""Flatten a nested list of integers recursively.

Expected output: flattened: [1, 2, 3, 4, 5]
Time: O(n) over all nested items; recursion uses stack space by depth.
"""


def flatten(items: list[int | list]) -> list[int]:
    result: list[int] = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


if __name__ == "__main__":
    print(f"flattened: {flatten([1, [2, [3, 4]], 5])}")
