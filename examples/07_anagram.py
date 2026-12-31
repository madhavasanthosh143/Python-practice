"""Check whether two strings contain the same letters, ignoring spaces/case.

Expected output: anagrams: True
Time: O(n log n); space: O(n).
"""


def are_anagrams(first: str, second: str) -> bool:
    clean = lambda text: sorted(character.casefold() for character in text if character.isalnum())
    return clean(first) == clean(second)


if __name__ == "__main__":
    print(f"anagrams: {are_anagrams('Dormitory', 'Dirty room')}")
