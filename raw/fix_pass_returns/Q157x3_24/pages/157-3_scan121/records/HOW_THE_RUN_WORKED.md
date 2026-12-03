# How the run worked: Q157x3_24_157-3_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_24_157-3_121

Page: cote 157-3, scan 121. Written by tools/done.py from out/progress.log, 2026-12-03 17:22:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:14:28 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=27
2026-12-03 17:15:51 UTC  CROP  P02 P02_c01.jpg scan_box=675,298,873,379 size=700x286
2026-12-03 17:15:52 UTC  CROP  P03 P03_c01.jpg scan_box=947,291,1154,392 size=700x342
2026-12-03 17:15:52 UTC  CROP  P04 P04_c01.jpg scan_box=376,477,558,581 size=700x400
2026-12-03 17:15:52 UTC  CROP  P07 P07_c01.jpg scan_box=713,565,990,684 size=700x301
2026-12-03 17:15:52 UTC  CROP  P07 P07_c02.jpg scan_box=1253,546,1498,637 size=700x260
2026-12-03 17:15:52 UTC  CROP  P08 P08_c01.jpg scan_box=564,770,767,857 size=700x300
2026-12-03 17:15:53 UTC  CROP  P14 P14_c01.jpg scan_box=777,1107,984,1283 size=700x595
2026-12-03 17:15:53 UTC  CROP  P14 P14_c02.jpg scan_box=471,1124,788,1225 size=700x223
2026-12-03 17:15:53 UTC  CROP  P18 P18_c01.jpg scan_box=1059,1329,1295,1403 size=700x219
2026-12-03 17:15:53 UTC  CROP  P20 P20_c01.jpg scan_box=254,1555,343,1643 size=700x692
2026-12-03 17:15:53 UTC  CROP  P27 P27_c01.jpg scan_box=561,2267,920,2340 size=700x142
2026-12-03 17:15:54 UTC  CROP  P27 P27_c02.jpg scan_box=1300,2227,1657,2318 size=700x178
2026-12-03 17:17:48 UTC  READINGS  places=9 letters=9 seen_sha256=c873a957b1398e313e57389261bd7ff42c727e346d02fee7d3bf2661002a92f1
2026-12-03 17:21:44 UTC  APPLY  places=9 changed=8 page_sha256=0767ad8ee7539d365341f8fe2ecd0a7de587500563880e253a235be34d9c3acb answers_sha256=461b0aaa72b21af7e9594d4d099a0855cf039f97d73261431c1cf8861f0e56f3 unknown_commands=0
2026-12-03 17:21:44 UTC  DONE  all conditions hold
2026-12-03 17:22:17 UTC  DONE  all conditions hold
```
