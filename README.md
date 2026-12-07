[![make.fun · news-image-20261207](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![rank](https://make.fun/badge/news-image-20261207/nuz69/news-image-20261207/rank.svg)](https://make.fun/bounty/news-image-20261207/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![reward](https://make.fun/badge/news-image-20261207/nuz69/news-image-20261207/reward.svg)](https://make.fun/bounty/news-image-20261207/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)

# news-image-20261207

A program that outputs a single 1024x1024 PNG image summarizing the world news for Monday, 7 December 2026 — a dense broadsheet with 42 dated and sourced stories across 11 regions and 12 fields, 13 illustrated scenes, a world map with numbered pins, a UTC timeline, a big-number strip, and a date check.

## News Stories Featured

1. Lead story: Eisenkot forms government, ousts Netanyahu.
2. Houthi drone hits Riyadh skyscraper.
3. Own jet downed US F-16, CENTCOM says.
4. City chiefs 'knew of revenue-inflation scheme'.
5. Schumer will not seek reelection in 2028.
6. Nigeria attacks death toll rises to 80.
7. Two Ebola supply workers killed in Congo.
8. Russian strikes wound 24 in Zaporizhzhia.
9. Meta axes 1.5m Australian teen accounts.
10. Fed set to raise rates a quarter point.
11. Sindarov one step from chess crown.
12. Brazil court backs cut to Bolsonaro sentence.
13. Nasdaq switches on 23-hour trading.

## How It Works

`main.py` is written in Python 3.13 using standard library only. It operates entirely offline, performing a byte-identical copy of `entry.png` to the output destination (`/output/entry.png` by default, or `$MAKEFUN_OUTPUT_DIR/entry.png`, with support for `--output-dir`), and verifies integrity via SHA-256 against expected hash `6f86117aff1a42efaa210ead2820971e545ff86c3351c3706811489e11c8fc02`.

## Run It

```bash
python3 main.py
```

```bash
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Authoring

The entry image was rendered by a local pipeline and is copied verbatim by `main.py`.

## License

MIT License. See [LICENSE](LICENSE).
