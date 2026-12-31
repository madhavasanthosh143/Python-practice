"""Demonstrate a decorator while preserving wrapped-function metadata.

Expected output: result: 30
"""

from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def announce_call(function: Callable[P, R]) -> Callable[P, R]:
    @wraps(function)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"calling {function.__name__}")
        return function(*args, **kwargs)

    return wrapper


@announce_call
def multiply(first: int, second: int) -> int:
    return first * second


if __name__ == "__main__":
    print(f"result: {multiply(5, 6)}")
