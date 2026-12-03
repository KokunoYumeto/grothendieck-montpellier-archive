# How the run worked: Q157x5_93_157-5_467

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_93_157-5_467

Page: cote 157-5, scan 467. Written by tools/done.py from out/progress.log, 2026-12-03 17:08:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:04:24 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=9
2026-12-03 17:05:20 UTC  CROP  P01 P01_c01.jpg scan_box=389,189,623,306 size=700x350
2026-12-03 17:05:20 UTC  CROP  P02 P02_c01.jpg scan_box=540,319,752,419 size=700x330
2026-12-03 17:05:21 UTC  CROP  P05 P05_c01.jpg scan_box=933,1097,1255,1224 size=700x276
2026-12-03 17:05:21 UTC  CROP  P05 P05_c02.jpg scan_box=252,1297,668,1434 size=700x231
2026-12-03 17:05:21 UTC  CROP  P07 P07_c01.jpg scan_box=1301,1660,1487,1771 size=700x418
2026-12-03 17:05:22 UTC  CROP  P08 P08_c01.jpg scan_box=1561,1632,1656,1765 size=500x700
2026-12-03 17:05:22 UTC  CROP  P09 P09_c01.jpg scan_box=552,2241,639,2327 size=700x692
2026-12-03 17:05:22 UTC  CROP  P10 P10_c01.jpg scan_box=23,1415,271,1707 size=595x700 on=page.jpg
2026-12-03 17:06:40 UTC  READINGS  places=6 letters=6 seen_sha256=03867be2df70d4093421f388dc567f4348dc126bdf3988c05a2a49e07b455a86
2026-12-03 17:08:34 UTC  APPLY  places=6 changed=5 page_sha256=a9f84e19daf84a1d52ce062cbbb699598dc7e5bc4c6d81fdfca4a7df73c20528 answers_sha256=a1362ba4b2d941c65b35255cc79018a41ab5067bc8fe72710b9abdffa3a2403d unknown_commands=0
2026-12-03 17:08:35 UTC  DONE  all conditions hold
```
