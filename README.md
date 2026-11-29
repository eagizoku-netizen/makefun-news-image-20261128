[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/eagizoku-netizen/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/eagizoku-netizen/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — Saturday 28 November 2026

One image summing up the world news of Saturday 28 November 2026, drawn
entirely in code with PIL (no AI-generated imagery).

![The World in One Day — Saturday 28 November 2026](news.png)

## The six stories

1. **Afghanistan — Blast near school kills 7 pupils.** Explosion at a
   mining-explosives store beside a school in Asadabad, Kunar. 7 pupils
   killed, up to 99 hurt. (AP / Reuters)
2. **Saudi Arabia — Houthi missiles intercepted.** The Saudi-led coalition
   intercepts projectiles aimed at Riyadh, including a cruise missile.
   The Houthis claim strikes on the airport and energy sites. (Reuters)
3. **Russia–Ukraine — Russia claims 1,246 drones downed.** Moscow says it
   downed 1,246 Ukrainian drones overnight, over 400 near Moscow. Not
   independently verified. Kyiv says Russia launched 162 and it downed 141.
   (Reuters / RFE/RL)
4. **Gulf of Oman — US fires on ship in Iran blockade.** US forces fire on
   the Palau-flagged Pacific Archer, which Washington says tried to break
   its blockade of Iran. (Reuters / Japan Times)
5. **Myanmar — Airstrike kills at least 30 at school.** A strike hits a
   school and monastery compound in a rebel-held village in Magway. At
   least 30 killed, including a baby and children. (Reuters)
6. **Taiwan — Elections and nuclear referendum.** Local elections across 22
   cities and counties, plus a referendum on reversing non-nuclear policy.
   China sends 33 warplanes and 8 warships nearby. (28 Nov 2026)

## How to run

```sh
python3 make_image.py   # draws news.png (1024x1024 PNG)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # validates and copies to out/entry.png
```

`main.py` uses only the Python standard library. It checks that `news.png`
is a valid PNG, 1024x1024, and at most 1 MiB, then copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `./out`).

## License

MIT — see [LICENSE](LICENSE).
