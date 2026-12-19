![Python Notes — Learn. Practice. Build.](assets/banner.svg)

# Python Notes

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![Level](https://img.shields.io/badge/level-beginner-blue)

A bilingual collection of Python programming notes and examples by Ercüment Çavuşoğlu.

[English](#english) · [Türkçe](#türkçe) · [Curriculum](#curriculum)

## English

Learn Python fundamentals through numbered source files. Python is a general-purpose language used in automation, web development, scientific computing and machine learning.

## Türkçe

Numaralandırılmış kaynak dosyalarıyla Python temellerini öğrenin. Python; otomasyon, web geliştirme, bilimsel hesaplama ve makine öğrenmesinde kullanılan genel amaçlı bir dildir.

## Quick start

```bash
git clone https://github.com/cavusogluercument/pythonnotes.git
cd pythonnotes
python --version
```

Python 3.12 is the recommended learning environment. Read each lesson before executing it; some examples may require interactive input or illustrate errors. Legacy lessons have not yet been runtime-validated.

## Curriculum

| Lesson | Topic | Source |
|---|---|---|
| 1 | Numbers and comments | [Open](001-numbers_type_operations_comment.py) |
| 2 | Variables | [Open](002-variable.py) |
| 3 | Data types | [Open](003-data_types.py) |
| 4 | Strings | [Open](004-strings.py) |
| 5 | Operators | [Open](005-operator.py) |
| 6 | Lists | [Open](006-lists.py) |
| 7 | Tuples | [Open](007-tuples.py) |
| 8 | Dictionaries | [Open](008-dictionarys.py) |
| 9 | Sets | [Open](009-sets.py) |
| 10 | Conditions | [Open](010-conditions.py) |
| 11 | Loops | [Open](011-Loops.py) |
| 12 | Functions | [Open](012-functions.py) |
| 13 | Exceptions | [Open](013-exceptions.py) |
| 14 | File handling | [Open](014-file_handling.py) |
| 15 | Modules | [Open](015-modules.py) |
| 16 | OOP | [Open](016-oop.py) |
| 17 | Generators | [Open](017-generators.py) |
| 18 | Decorators | [Open](018-decorators.py) |

| 13 | Exceptions | [Open](013-exceptions.py) |
| 14 | File handling | [Open](014-file_handling.py) |
| 15 | Modules | [Open](015-modules.py) |
| 16 | OOP | [Open](016-oop.py) |
| 17 | Generators | [Open](017-generators.py) |
| 18 | Decorators | [Open](018-decorators.py) |
| 19 | Comprehensions | [Open](019-comprehensions.py) |
| 20 | Functional tools | [Open](020-functional_tools.py) |
| 21 | Type hints | [Open](021-type_hints.py) |
| 22 | Regular expressions | [Open](022-regular_expressions.py) |
| 23 | JSON and CSV | [Open](023-json_csv.py) |
| 24 | DateTime | [Open](024-datetime.py) |
| 25 | Logging | [Open](025-logging.py) |
| 26 | SQLite | [Open](026-sqlite.py) |
| 27 | REST API | [Open](027-rest_api.py) |
| 28 | Unit testing | [Open](028-unit_testing.py) |
| 29 | Async Python | [Open](029-async_python.py) |
| 30 | Multithreading | [Open](030-multithreading.py) |

## Learning method / Öğrenme yöntemi

1. Read the lesson / Konuyu oku.
2. Predict the output / Çıktıyı tahmin et.
3. Experiment with the code / Kodu değiştirerek dene.
4. Solve a practice problem / Alıştırma çöz.

## Roadmap

- [x] Fundamentals, collections and control flow notes
- [x] Exceptions, modules and file handling examples
- [x] OOP, generators and decorators examples
- [ ] Dedicated type hints lesson
- [x] Initial exercises and mini projects
- [x] CI configuration and initial unit tests
- [ ] Review legacy lessons and confirm CI results

## Learning portal

Open the [Python Notes Academy](https://cavusogluercument.github.io/pythonnotes/) for searchable lessons, code previews, progress tracking and a 50-question quiz. GitHub Pages must be configured to publish from the `main` branch `/docs` folder.

## Academy screenshots

The screenshot workflow captures the live GitHub Pages site at desktop and mobile viewport sizes and commits the PNG files here:

- [Desktop screenshot](screenshots/academy-desktop.png)
- [Mobile screenshot](screenshots/academy-mobile.png)

Screenshots are refreshed automatically after changes under `docs/` once GitHub Pages has deployed.

## Practice and projects

- [Exercises](exercises/README.md) and [reference solutions](exercises/solutions.py)
- [Mini projects](projects/README.md)

## Validation

```bash
python -m unittest discover -s tests -v
```

[![Python CI](https://github.com/cavusogluercument/pythonnotes/actions/workflows/ci.yml/badge.svg)](https://github.com/cavusogluercument/pythonnotes/actions/workflows/ci.yml)

CI targets Python 3.10–3.13 for lessons 013–030, mini projects and exercise tests. Legacy lessons 001–012 are excluded pending review.

## Resources

- [Official Python tutorial](https://docs.python.org/3/tutorial/)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)

## Author

[Ercüment Çavuşoğlu](https://github.com/cavusogluercument)
