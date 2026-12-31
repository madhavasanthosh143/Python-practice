"""Validate matching (), [], and {} brackets with a stack.

Expected output: valid: True
Time: O(n); space: O(n).
"""


def is_valid_parentheses(text: str) -> bool:
    opening = {"(": ")", "[": "]", "{": "}"}
    stack: list[str] = []
    for character in text:
        if character in opening:
            stack.append(character)
        elif character in opening.values():
            if not stack or opening[stack.pop()] != character:
                return False
    return not stack


if __name__ == "__main__":
    print(f"valid: {is_valid_parentheses('{[()]}')}")
