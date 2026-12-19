![Python Notes — Learn. Practice. Build.](assets/banner.svg)

# Python Notes

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![Level](https://img.shields.io/badge/level-beginner%20to%20advanced-blue) [![Python CI](https://github.com/cavusogluercument/pythonnotes/actions/workflows/ci.yml/badge.svg)](https://github.com/cavusogluercument/pythonnotes/actions/workflows/ci.yml) [![Browser tests](https://github.com/cavusogluercument/pythonnotes/actions/workflows/browser-tests.yml/badge.svg)](https://github.com/cavusogluercument/pythonnotes/actions/workflows/browser-tests.yml)

An open-source Python learning platform by Ercüment Çavuşoğlu, combining 30 source-code lessons, browser-based practice, assessments and mini projects.

**[Launch Python Notes Academy](https://cavusogluercument.github.io/pythonnotes/)**

## Python Quest / Python Macerası

**[Play Python Quest / Oyunu başlat](https://cavusogluercument.github.io/pythonnotes/quest.html)**

A bilingual, browser-based gamified learning experience built on the original Python Notes curriculum. / Orijinal Python Notes müfredatına dayanan çift dilli, tarayıcı tabanlı oyunlaştırılmış eğitim deneyimi.

| Module / Modül | Scope / Kapsam |
|---|---|
| [Quest](docs/quest.html) | 30 missions across six worlds / Altı dünyada 30 görev |
| [Training](docs/training.html) | 30 output prediction lessons / 30 çıktı tahmin dersi |
| [Arena](docs/arena.html) | 9 bug, puzzle and boss tasks / 9 arena görevi |
| [Code Battle](docs/battle.html) | 6 coding missions / 6 kod görevi |
| [Adaptive](docs/adaptive.html) | 12 questions, three difficulty levels / 12 soru, üç zorluk |
| [Time Attack](docs/time-attack.html) | 12 questions, timed and untimed / 12 soru, süreli ve süresiz |
| [Project Builder](docs/project-builder.html) | 8 function-building tasks / 8 fonksiyon geliştirme görevi |
| [Daily Quest](docs/daily.html) | Daily practice and spaced review / Günlük pratik ve aralıklı tekrar |
| [Profile](docs/profile.html) | XP, avatars and achievements / XP, karakterler ve başarılar |
| [Shop](docs/shop.html) | Virtual cosmetic rewards / Sanal görsel ödüller |
| [Academies](docs/academies.html) | Eight specialization roadmaps / Sekiz uzmanlık yol haritası |

### Release status / Sürüm durumu

Latest verified GitHub Actions results: Python CI and GitHub Pages deployment passed on commit `4c50504`; the Academy browser test suite passed on commit `5c0fc89`. The browser suite covers core Quest navigation, mission persistence, adaptive/time-attack interfaces, academy/shop/profile pages and key Academy flows. This is not exhaustive validation of every gameplay path. Progress remains browser-local; there are no online accounts or real-money purchases. Specialization roadmaps are learning plans, not complete specialist courses. / En son doğrulanmış GitHub Actions sonuçları: Python CI ve GitHub Pages dağıtımı `4c50504` commit'inde; Akademi tarayıcı testleri ise `5c0fc89` commit'inde başarılı. Tarayıcı testleri temel Quest gezinmesini, görev ilerlemesinin kaydını, adaptif/süreli oyun arayüzlerini, akademi/mağaza/profil sayfalarını ve temel Akademi akışlarını kapsar. Bu, tüm oyun yollarının eksiksiz doğrulandığı anlamına gelmez. İlerleme tarayıcıda saklanır; çevrim içi hesap ve gerçek para ödemesi yoktur. Uzmanlık akademileri tam uzmanlık kursları değil, öğrenme yol haritalarıdır.

## Platform features

| Feature | Scope |
|---|---|
| Curriculum | 30 lessons, beginner to advanced |
| Knowledge checks | 50 quiz questions and a 100-question exam |
| Practice | 30 coding challenges with automatic test definitions |
| Playground | Python execution in the browser via Pyodide |
| Dashboard | Local progress, exam history, six achievements and completion certificate |
| Projects | Engineering calculator and expense tracker |
| Quality | Python CI matrix and Playwright browser smoke tests |

[Playground](https://cavusogluercument.github.io/pythonnotes/playground.html) · [Challenges](https://cavusogluercument.github.io/pythonnotes/challenges.html) · [Exam](https://cavusogluercument.github.io/pythonnotes/exam.html) · [Dashboard](https://cavusogluercument.github.io/pythonnotes/dashboard.html)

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
- [x] Dedicated type hints lesson
- [x] Initial exercises and mini projects
- [x] CI configuration and initial unit tests
- [x] Browser playground, assessments and student dashboard
- [x] Browser smoke test workflow
- [ ] Full runtime review of legacy lessons and all browser grading scenarios

## Lesson guide

Read the [30-lesson study guide](docs/LESSON_GUIDE.md) for learning outcomes, execution notes and a suggested study routine.

## Learning portal

Open the [Python Notes Academy](https://cavusogluercument.github.io/pythonnotes/) for searchable lessons, code previews, progress tracking and a 50-question quiz. GitHub Pages must be configured to publish from the `main` branch `/docs` folder.

## Earlier Academy screenshots (v2 era; not current Quest UI)

### Desktop
![Python Notes Academy desktop screenshot](screenshots/academy-desktop.png)

### Mobile
![Python Notes Academy mobile screenshot](screenshots/academy-mobile.png)


### Coding challenges
![Coding challenges](screenshots/challenges.png)

### Python playground
![Python playground](screenshots/playground.png)

### Mastery exam
![Mastery exam](screenshots/exam.png)

### Student dashboard
![Student dashboard](screenshots/dashboard.png)

## Practice and projects

- [Exercises](exercises/README.md) and [reference solutions](exercises/solutions.py)
- [Mini projects](projects/README.md)

## Validation

```bash
python -m unittest discover -s tests -v
```

[![Python CI](https://github.com/cavusogluercument/pythonnotes/actions/workflows/ci.yml/badge.svg)](https://github.com/cavusogluercument/pythonnotes/actions/workflows/ci.yml)

CI compiles all 30 lessons on Python 3.10–3.13 and smoke-tests lessons 013–030 and mini projects. Lessons 001–012 are not fully runtime-validated. Browser smoke tests cover navigation and progress tracking; full Pyodide execution coverage remains a work in progress.

### Run the portal locally

```bash
python -m http.server 8000 --directory docs
```

Open `http://localhost:8000`. Pyodide and syntax highlighting use external CDNs. Progress and exam results are stored locally in the browser, without account synchronization. Certificates are self-reported and not accredited.

## License

[MIT](LICENSE)

## Resources

- [Official Python tutorial](https://docs.python.org/3/tutorial/)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)

## Author

[Ercüment Çavuşoğlu](https://github.com/cavusogluercument)
