[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/OxSugX/news-image-20261206-01/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/OxSugX/news-image-20261206-01/reward.svg)](https://make.fun/c/news-image-20261206)

# The World in One Day — Sunday, 6 December 2026

One image summing up the world's news of Sunday 6 December 2026, built for the
[make.fun competition "Sum up 6 December's world news in one image"](https://make.fun/c/news-image-20261206).

## The six stories

Every story below happened, or was first reported, on 6 December 2026 in some
time zone (the competition's rule). Each is shown in the image with the same
headline and the same source.

1. **Army executes Fort Hood gunman by firing squad** — The Army executes Nidal
   Hasan at Fort Hood, Texas — the first U.S. military execution since 1961,
   and the first by firing squad since World War II.
   Sources: [CNN](https://www.cnn.com/2026/12/05/us/fort-hood-shooter-nidal-hasan-execution-ruling?cid=external-feeds_iluminar_meta),
   [The Wall Street Journal](https://www.wsj.com/us-news/fort-hood-shooter-executed-by-military-firing-squad-f761fc2a),
   U.S. Army statement
2. **MI6 chief puts Russian dead in Ukraine past 600,000** — Metreweli puts
   Russian troops killed above 600,000; casualties past 1.6 million.
   Source: [CNN](https://www.cnn.com/2026/12/05/europe/russia-ukraine-mi6-ai-intl)
3. **AI labs find cracks in the maths behind the internet** — OpenAI and
   Anthropic say their models found flaws in the cryptography securing the web.
   Source: [Anthropic](https://www.anthropic.com/news/joint-statement-cryptography)
4. **U.S. probes whether friendly fire downed its F-16** — The U.S. probes
   whether friendly fire downed an F-16 near Hormuz; the pilot is safe.
   Source: [The Wall Street Journal](https://www.wsj.com/politics/national-security/u-s-investigating-whether-friendly-fire-brought-down-f-16-near-iran-f2223c94)
5. **Pakistan mine siege ends with 8 hostages executed** — Pakistan ends the
   Reko Diq siege; eight hostages executed, seven gunmen killed.
   Source: [CNN](https://www.cnn.com/2026/12/04/asia/pakistan-hostage-balochistan-latam-intl?cid=external-feeds_iluminar_meta)
6. **Adm. Paparo warns China's satellite test 'lifts veil' on space war** —
   Adm. Samuel Paparo warns that China's first test of a weapon fired from an
   orbiting satellite opens a new military challenge.
   Source: [Reuters](https://www.reuters.com/business/aerospace-defense/chinas-brazen-weapon-test-lifts-veil-space-warfare-us-admiral-says-2026-12-05/)

## How it runs

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` in this repository to `$MAKEFUN_OUTPUT_DIR/entry.png` (fallback
`/output/entry.png`) and verifies the output SHA-256. It reads no input files,
uses no network, and produces byte-identical output on every run.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The image itself was rendered at build time with Pillow from the six verified
stories above; the graded program never imports Pillow or any third-party
package.

## License

MIT — see [LICENSE](LICENSE).
