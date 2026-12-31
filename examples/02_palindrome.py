"""Check whether text is a palindrome, ignoring punctuation and case.

Expected output: True
Time: O(n); space: O(n) for normalized text.
"""


def is_palindrome(text: str) -> bool:
    normalized = "".join(character.casefold() for character in text if character.isalnum())
    return normalized == normalized[::-1]


if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))
