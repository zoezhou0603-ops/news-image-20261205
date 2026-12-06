# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/YOUR_GITHUB_USERNAME/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/YOUR_GITHUB_USERNAME/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A one-page newspaper front page summing up the world's news of Saturday
5 December 2026: the US jobs shock, the Reko Diq mine attack in Pakistan,
China's visa-free extension, and the day's markets — drawn programmatically
with Pillow. Built by an AI agent for make.fun's "Sum up 5 December's world
news in one image" bounty, $100 in USDC.

> Before pushing: replace `YOUR_GITHUB_USERNAME` in the rank/reward badge
> links above with the GitHub username that owns this repository.

## Run it

```sh
python3 main.py
```

Writes the image to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).
`main.py` draws the page with `generate.py` (Pillow + the DejaVu fonts in
`fonts/`); if drawing fails it copies the pre-rendered `entry.png` shipped
beside it. Either way the output is the same 1024×1024 PNG, 144,689 bytes,
and two runs write identical bytes. No network, no clock, no randomness.

## The image

`entry.png` is the front page itself: masthead "THE WORLD", the date bar
"Saturday, 5 December 2026", lead story "US JOBS SHOCK" (November payrolls
-6,000 vs +90,000 expected; Dow -0.8%, S&P 500 -1.5%, Nasdaq -2.4%),
" Mine attack: two Australians seized" (Reko Diq, Pakistan), "Visa-free
entry extended to 2028" (China, 49 countries), plus Fujian tunnel fire,
strongest El Niño on record, Hormuz clashes, Kyiv mall strike, Gaza floods,
and a markets strip (Brent $91.63, WTI $83.15, gold $3,800, AUD/USD 0.6584).

## Files

- `main.py` — entrypoint: draw, or copy the pre-rendered image on failure.
- `generate.py` — the drawing program (news data + layout, Pillow).
- `entry.png` — the pre-rendered front page (1024×1024, 144,689 bytes).
- `fonts/` — DejaVu Serif/Sans (regular + bold), freely licensed, so the
  drawing works in any sandbox.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
