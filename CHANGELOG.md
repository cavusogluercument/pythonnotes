# Changelog

## Unreleased — 2.0.0 candidate

### Added
- 30 structured Python lessons, exercises, reference solutions and two mini projects.
- Searchable Academy, code previews, local progress and 50-question quiz.
- 100-question mastery exam with review and local history.
- 30 coding challenges and automatic grading definitions.
- Pyodide browser playground, student dashboard, six achievements, learning analytics and printable self-reported certificate.
- Python 3.10–3.13 CI, Playwright smoke tests and screenshot workflow.

### Fixed
- Quiz form binding, exam navigation, challenge progress tracking and repeated syntax highlighting.
- Completed MIT license text and removed duplicate curriculum rows.

### Release gates
- Confirm latest browser smoke test and Pages deployment.
- Validate Pyodide execution and grading scenarios; legacy lesson runtime coverage remains incomplete.
- Refresh screenshots for the final build.

## Python Quest validation milestone — 2026-12-19

### Added
- Quest browser smoke coverage for mobile navigation, mission persistence, training lesson count, adaptive quiz UI, untimed Time Attack, academy cards, shop, profile XP and key route availability.
- Browser CI now runs the Quest smoke suite; the legacy Academy smoke test was updated for the redesigned lesson completion control.

### Verified
- GitHub Actions on commit `5c0fc89e8780c3b02b617b7d7a47633085e8d3ac`: Python CI passed, Academy browser tests passed, and GitHub Pages deployment passed.

### Known limitations
- Progress is browser-local; no account backend or cross-device synchronization.
- Specialization academies are roadmaps, not complete specialist courses.
- Smoke tests cover key UI paths, not every gameplay state or the correctness of every Python exercise.
- No v3.0.0 release tag has been published.
