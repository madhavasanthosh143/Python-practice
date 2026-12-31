# Python Practice

A runnable study pack with 20 standalone Python interview programs and focused
FastAPI, SQLite, and Boto3 examples. All examples are small, commented, and
include their expected output in the source docstring and the index below.

## Setup and verification

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Push practice changes

After completing a practice, push all new and modified files to GitHub:

```powershell
.\practice_push.ps1 "Practice: logical operators"
```

The test suite launches every example as a separate Python process and checks
its expected output. FastAPI is tested with its in-process `TestClient`. The
Boto3 example uses Botocore `Stubber`; it does not connect to AWS or require
credentials.

Run an individual core program, for example:

```powershell
.\.venv\Scripts\python.exe examples\01_two_sum.py
```

Run the API locally:

```powershell
.\.venv\Scripts\python.exe -m uvicorn integrations.fastapi_app:app --reload
```

Then open `http://127.0.0.1:8000/docs`. The API keeps no persistent data.

## Core coding programs and expected outputs

| File | Topic | Expected output |
| --- | --- | --- |
| `01_two_sum.py` | Hash map, one-pass lookup | `indices: (0, 1)` |
| `02_palindrome.py` | String normalization | `True` |
| `03_fibonacci.py` | Iteration, sequence generation | `first 7: [0, 1, 1, 2, 3, 5, 8]` |
| `04_factorial.py` | Iteration, input validation | `5! = 120` |
| `05_prime_check.py` | Divisibility, square-root bound | `29 is prime: True` |
| `06_fizzbuzz.py` | Conditions, divisibility | `1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz` |
| `07_anagram.py` | Frequency counting | `anagrams: True` |
| `08_character_frequency.py` | Dictionary counting | `{'p': 2, 'y': 1, 't': 1, 'h': 1, 'o': 1, 'n': 1}` |
| `09_remove_duplicates.py` | Set membership, stable order | `unique: [3, 1, 2]` |
| `10_binary_search.py` | Sorted arrays, O(log n) search | `index of 7: 3` |
| `11_merge_sorted_lists.py` | Two pointers | `merged: [1, 2, 3, 4, 6, 8]` |
| `12_second_largest.py` | Single-pass tracking | `second largest: 7` |
| `13_valid_parentheses.py` | Stack | `valid: True` |
| `14_flatten_list.py` | Recursion | `flattened: [1, 2, 3, 4, 5]` |
| `15_word_count.py` | String splitting, dictionary | `{'python': 2, 'is': 1, 'fun': 1}` |
| `16_list_transformations.py` | Comprehensions, filtering | `squares of evens: [4, 16, 36]` |
| `17_generator_batches.py` | Generators, lazy iteration | `batches: [[1, 2], [3, 4], [5]]` |
| `18_timing_decorator.py` | Decorators, wrapper metadata | `result: 30` |
| `19_oop_bank_account.py` | Encapsulation, invariants | `balance: 70` |
| `20_oop_shapes.py` | Inheritance, polymorphism, ABC | `areas: [12.0, 12.57]` |

## Theory quick review

### Python fundamentals

- **Mutable vs immutable:** lists and dictionaries can change in place;
  integers, strings, and tuples cannot. A function default should not be a
  mutable object because it is created once and shared across calls.
- **Equality vs identity:** `==` compares values; `is` checks object identity.
  Use `is None` for the singleton `None`.
- **Hash maps and sets:** average-case membership and lookup are O(1), making
  them useful for counting, deduplication, and complement lookup (Two Sum).
- **Complexity:** binary search is O(log n) time on sorted data; sorting is
  typically O(n log n); a full scan is O(n). State auxiliary-space costs too.
- **Exceptions:** raise a specific exception for invalid inputs, and catch
  errors only where the program can recover or add useful context.
- **Generators:** `yield` computes values on demand, reducing memory use for
  large sequences or streams. Iterators are exhausted as they are consumed.
- **Decorators:** accept a callable and return a callable; `functools.wraps`
  preserves metadata and improves introspection.

### OOP concepts in the examples

- **Encapsulation:** `BankAccount` keeps its balance behind methods and
  enforces that withdrawals cannot exceed the available balance.
- **Abstraction:** `Shape` declares an abstract `area()` interface without
  prescribing how every shape calculates it.
- **Inheritance:** `Rectangle` and `Circle` implement the shared `Shape`
  interface.
- **Polymorphism:** a caller can invoke `area()` on different `Shape` objects
  without branching on their concrete types.
- **Composition vs inheritance:** prefer composing collaborating objects when
  a type is not truly a specialized form of another type.

### FastAPI

`integrations/fastapi_app.py` shows typed path parameters, Pydantic response
models, automatic OpenAPI documentation, and framework-managed input validation.
In production, add configuration/secrets management, authentication, logging,
database sessions, and a deployment health/readiness strategy.

### SQL

`integrations/sqlite_crud.py` uses SQLite from the Python standard library. It
demonstrates parameterized statements (not string interpolation), transactions,
and basic CRUD. SQL injection is prevented by binding values as parameters.
For production, use migrations, constraints, indexes, connection lifecycle
management, and least-privilege database credentials.

### Boto3 / DevOps automation

`integrations/boto3_s3_inventory.py` lists S3 buckets using an injected Boto3
client. Its executable demo uses `Stubber` to validate the AWS request and
return a deterministic response without contacting AWS. For real deployments,
use IAM roles or another standard credential provider, least privilege,
pagination where required, structured logging, retries for transient errors,
and a dry-run/approval boundary for changes. Do not hard-code credentials.

## All runnable examples

```text
examples/01_two_sum.py
...
examples/20_oop_shapes.py
integrations/fastapi_app.py
integrations/sqlite_crud.py
integrations/boto3_s3_inventory.py
```
