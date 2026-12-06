# BUILD-PLAN — news-image-20261206

## Competition
- Slug: `news-image-20261206` — "Sum up 6 December's world news in one image". $100, 50 places (1st $20). No entry fee. Opens 6 Dec 07:00 WIB, closes 8 Dec 07:00 WIB, results 22 Dec.
- Deliverable: program at repo root (`main.py`, Python 3.13, stdlib ONLY) that writes one image to `/output/entry.png` — PNG, ≤1 MiB, ≤1024×1024, no network, runs twice byte-identical.
- Judge: z-ai/glm-5.3-flash, pairwise. Criteria in order: (1) names the day + specific events of 6 Dec, (2) selection & breadth across regions/fields, (3) readable from the image alone, (4) faithful, no hype/speculation as fact, (5) craft, legible ~300px.

## Stories — FINAL 6 (all verified 6 Dec 2026, any-timezone rule)
RULES.txt: event happened OR first reported on 6 Dec 2026 in ANY time zone. All six below were first reported on 6 Dec in Asian time zones (WIB/JST); each verified against a live source with event date + first-report date checked.

1. **HERO — Army executes Fort Hood gunman by firing squad.** Nidal Hasan executed at Fort Hood, Texas, 1:14 p.m. CT Sat 5 Dec = 02:14 WIB Sun 6 Dec; pronounced dead 1:17 p.m. CT. First U.S. military execution since 1961; first by firing squad since WWII. 14-soldier squad (4 live, 9 blanks, 1 officer). Source: CNN https://www.cnn.com/2026/12/05/us/fort-hood-shooter-nidal-hasan-execution-ruling?cid=external-feeds_iluminar_meta (also WSJ, AP, U.S. Army statement).
2. **MI6 chief puts Russian dead in Ukraine past 600,000.** MI6 chief Blaise Metreweli, Doha Forum, Sat 5 Dec 18:41 UTC = 01:41 WIB 6 Dec: >600,000 Russian troops killed; total casualties >1.6M; ~50,000/month. Source: CNN https://www.cnn.com/2026/12/05/europe/russia-ukraine-mi6-ai-intl
3. **AI labs find cracks in the maths behind the internet.** OpenAI + Anthropic joint statement (published 2026-12-05T00:00Z; posted 12:21 p.m. ET 5 Dec = 00:21 WIB 6 Dec): AI models found flaws in the cryptography securing the web; no immediate threat; urge post-quantum migration by H1 2027. Source: https://www.anthropic.com/news/joint-statement-cryptography
4. **U.S. probes whether friendly fire downed its F-16.** WSJ Sat 5 Dec (in Asia 6 Dec): U.S. investigates whether friendly fire brought down an F-16 near the Strait of Hormuz (crashed Fri 4 Dec); pilot ejected safely, rescued by Saronic Corsair drone boat. Source: WSJ https://www.wsj.com/politics/national-security/u-s-investigating-whether-friendly-fire-brought-down-f-16-near-iran-f2223c94
5. **Pakistan mine siege ends with 8 hostages executed.** Conclusion Sat night 5 Dec PKT = ~00:00–01:00 WIB 6 Dec: gunmen executed 8 hostages (1 Australian, 2 South Africans, 5 Pakistanis); 1 soldier killed; all 7 gunmen killed; 1,251 workers evacuated. Source: CNN https://www.cnn.com/2026/12/04/asia/pakistan-hostage-balochistan-latam-intl?cid=external-feeds_iluminar_meta
6. **U.S. admiral warns China's satellite test 'lifts veil' on space war.** Adm. Samuel Paparo, Reagan Forum Sat 5 Dec (Reuters 5 Dec; in Asia 6 Dec): China's first test of a weapon fired from an orbiting satellite (Shiyan-33, late Oct) opens a new military challenge. Source: Reuters https://www.reuters.com/business/aerospace-defense/chinas-brazen-weapon-test-lifts-veil-space-warfare-us-admiral-says-2026-12-05/

REJECTED (not 6 Dec anywhere): China Fujian tunnel fire (4 Dec); Trump 300% tariff threat (speech Fri 4 Dec); Waltz press-secretary pick (announced Fri night 4 Dec); Nvidia 10-Q delay (4 Dec); TSMC 5th Arizona fab (4 Dec); Gambia vote (5 Dec, results pending); Henna UNESCO (date unverified); Dominica election (16 Dec).

## Design (image, 1024×1024 PNG)
- Masthead: "THE WORLD IN ONE DAY — SUNDAY, 6 DECEMBER 2026".
- 6 verified 6-Dec stories, one hero (largest panel) + 5 panels in a clean grid. Each panel: a drawn scene (PIL, build-time only — the graded program never imports PIL) + 2–4 word headline + one short factual line.
- Palette: deep navy masthead, warm paper background, one accent colour per panel family. All text rendered with a DejaVu font available on the VM; verify legibility at 300px wide.
- Every story must have happened OR first been reported on 6 Dec 2026 (RULES.txt disjunctive) — verify event date AND first-report date per story, with source URL recorded in README.
- Headline verb must match the summary verb (lesson from 4 Dec).

## Program (main.py, stdlib only)
- Reads `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` from env (fallback `/input`, `/output`).
- Copies the pre-rendered `entry.png` (held in the repo) to `$OUTPUT/entry.png` with `shutil`/`hashlib`/`os`/`sys` only. No third-party imports.
- NEVER chmod/mkdir/remove/rename the `/output` ROOT itself; only chmod folders/files it creates INSIDE /output (0755 dirs, 0644 files) immediately after creating them.
- Deterministic: same bytes every run (pure copy, no timestamps in output).

## Test loop
1. Render entry.png with PIL (build-time only) → check 1024×1024, ≤1 MiB, PNG valid.
2. Run main.py twice with env-var dirs → byte-identical (sha256 compare).
3. Grader-env check: Pillow-free venv run + `grade-local` (process driver — no Docker on this VM; main.py reviewed line-by-line first) on the same code → ALLOW only if both pass.
4. Reviser (1 genuine small edit) → Judge → Mock-judge → bundle + kit-check (target 15/0).

## Risks / lessons carried over
- Pillow import at runtime = REJECTED (4 Dec). Stdlib-only copy pattern only.
- README must use the 3 live make.fun badges (badge + rank + reward .svg) — img.shields.io = 422 repo_readme.
- README lists the SAME 6 stories + source URLs as the image (mock-judge caught stale README 4 Dec).
- Repo created after open (done 08:30 WIB). Build in-session from 08:28 WIB; kit `record` REFUSED this bounty (HTTP 400 — bundle-upload transcripts, not live recording, same as 5 Dec build), so transcripts go in as a bundle, not a recording.
