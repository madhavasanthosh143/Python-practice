"""Count each character in first-seen order.

Expected output: {'p': 2, 'y': 1, 't': 1, 'h': 1, 'o': 1, 'n': 1}
Time: O(n); space: O(k), where k is the number of distinct characters.
"""


def character_frequency(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for character in text:
        counts[character] = counts.get(character, 0) + 1
    return counts


if __name__ == "__main__":
    print(character_frequency("pythpon"))
