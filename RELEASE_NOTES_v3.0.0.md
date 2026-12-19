# Python Quest v3.0.0 — Release notes (draft)

> Draft only. This file does not publish a GitHub Release or create the v3.0.0 tag.

## Highlights

- Bilingual (Turkish/English) Python learning experience.
- 30 curriculum lessons and 30 output-prediction training modules.
- Quest worlds, Arena, Code Battle, Adaptive Quest and Time Attack.
- Project Builder practice missions.
- Daily practice and spaced-review queue.
- Local player profile, XP, achievements, cosmetic inventory and virtual shop.
- Eight specialization roadmaps.

## Validation recorded

- Python CI passed on commit `8cc55c3906417822b68a4b679d5033d7a290687d`.
- GitHub Pages deployment passed on the same commit.
- Academy browser tests passed on commit `5c0fc89e8780c3b02b617b7d7a47633085e8d3ac`.
- The browser smoke suite is not exhaustive; verify all game flows manually before calling this a stable production release.

## Known limitations

- Player progress is stored in the browser's local storage; there is no account backend or cross-device sync.
- The specialization academies are roadmaps, not complete specialist courses.
- Character art and several game rewards are emoji-based placeholders.
- Not every exercise and gameplay state has comprehensive automated coverage.

## Before publishing

1. Open the live site on desktop and mobile and manually test each game mode.
2. Verify links, language switching, local progress, shop purchases and profile totals.
3. Capture genuine screenshots from the deployed site and add them to the repository.
4. Re-run CI and Pages deployment after any fixes.
5. Only then publish GitHub Release `v3.0.0` from the validated default-branch commit.
