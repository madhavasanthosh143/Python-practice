"""Count normalized words in a sentence.

Expected output: {'python': 2, 'is': 1, 'fun': 1}
Time: O(n); space: O(k) for k distinct words.
"""


def word_count(sentence: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in sentence.casefold().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


if __name__ == "__main__":
    print(word_count("Python is fun Python"))
