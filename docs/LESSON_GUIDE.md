# Python Notes — Lesson guide

This guide explains what to focus on in each lesson and how to run it.

## Before you start

- Recommended: Python 3.12 (examples target Python 3.10+).
- Run commands from the repository root.
- Some introductory lessons ask for keyboard input. Follow the prompts.
- Lesson 027 uses a local offline example by default; add `--live` to make an external HTTP request.
- Lesson 014 uses a temporary directory, so it does not overwrite your own files.

## Curriculum and learning outcomes

| # | Topic | What you should be able to do |
|---:|---|---|
| 01 | Numbers and comments | Use int, float, complex, arithmetic and precedence. |
| 02 | Variables | Assign values, use identifiers and understand dynamic typing. |
| 03 | Data types | Convert input strings and inspect Python types. |
| 04 | Strings | Slice, format and manipulate immutable text. |
| 05 | Operators | Compare values, test identity and assign values. |
| 06 | Lists | Index, mutate, copy and iterate over lists. |
| 07 | Tuples | Use immutable sequences and single-item tuples. |
| 08 | Dictionaries | Store key-value pairs and retrieve values safely. |
| 09 | Sets | Store unique hashable values and use set operations. |
| 10 | Conditions | Build if/elif/else decision trees. |
| 11 | Loops | Repeat work with for, while, range and enumerate. |
| 12 | Functions | Define reusable functions, parameters and return values. |
| 13 | Exceptions | Handle expected errors without hiding unrelated failures. |
| 14 | File handling | Read and write text safely with pathlib and context managers. |
| 15 | Modules | Reuse standard-library functionality and imports. |
| 16 | OOP | Model data and behavior with classes and dataclasses. |
| 17 | Generators | Produce values lazily with yield. |
| 18 | Decorators | Wrap functions while preserving metadata. |
| 19 | Comprehensions | Build lists, sets and dictionaries declaratively. |
| 20 | Functional tools | Transform and filter sequences with map and filter. |
| 21 | Type hints | Document interfaces with annotations. |
| 22 | Regular expressions | Find and validate text patterns. |
| 23 | JSON and CSV | Serialize structured data and tabular records. |
| 24 | DateTime | Work with timezone-aware timestamps and durations. |
| 25 | Logging | Record application events at appropriate levels. |
| 26 | SQLite | Execute parameterized SQL against a local database. |
| 27 | REST API | Retrieve JSON over HTTP with an explicit live option. |
| 28 | Unit testing | Verify behavior with unittest assertions. |
| 29 | Async Python | Run concurrent coroutines with asyncio. |
| 30 | Multithreading | Run I/O-style tasks with a thread pool. |

## Suggested study routine

1. Read the lesson and predict each output before running it.
2. Run the file and compare actual output with your prediction.
3. Change one input or expression and explain the difference.
4. Complete the exercises without looking at the reference solutions.
5. Build one mini project and add a test for each new behavior.

## Validation

Run the unit tests:

```bash
python -m unittest discover -s tests -v
```

Compile all lessons and projects:

```bash
python -m compileall -q .
```

The GitHub Actions workflow additionally smoke-tests lessons 013–030 and the mini projects across Python 3.10–3.13. Lessons 001–012 contain interactive prompts and are compile-checked rather than automatically executed.
