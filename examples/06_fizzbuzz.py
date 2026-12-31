"""Print FizzBuzz labels for integers from 1 through limit.

Expected output: 1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz
Time: O(n); space: O(n) for the returned labels.
"""


def fizzbuzz(limit: int) -> list[str]:
    labels: list[str] = []
    for number in range(1, limit + 1):
        if number % 15 == 0:
            labels.append("FizzBuzz")
        elif number % 3 == 0:
            labels.append("Fizz")
        elif number % 5 == 0:
            labels.append("Buzz")
        else:
            labels.append(str(number))
    return labels


if __name__ == "__main__":
    print(" ".join(fizzbuzz(10)))
