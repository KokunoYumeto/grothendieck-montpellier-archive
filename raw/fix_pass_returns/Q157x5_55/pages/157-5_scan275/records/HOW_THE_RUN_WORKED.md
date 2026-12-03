# How the run worked: Q157x5_55_157-5_275

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_55_157-5_275

Page: cote 157-5, scan 275. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:12:20 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=19
2026-12-03 20:12:45 UTC  CROP  P01 P01_c01.jpg scan_box=207,206,720,286 size=700x109
2026-12-03 20:12:45 UTC  CROP  P03 P03_c01.jpg scan_box=514,371,724,469 size=700x327
2026-12-03 20:12:46 UTC  CROP  P05 P05_c01.jpg scan_box=1416,606,1650,722 size=700x347
2026-12-03 20:12:46 UTC  CROP  P07 P07_c01.jpg scan_box=1235,844,1418,985 size=700x539
2026-12-03 20:12:46 UTC  CROP  P08 P08_c01.jpg scan_box=376,1105,659,1209 size=700x257
2026-12-03 20:12:46 UTC  CROP  P09 P09_c01.jpg scan_box=748,1200,1056,1328 size=700x291
2026-12-03 20:12:46 UTC  CROP  P09 P09_c02.jpg scan_box=1104,1250,1519,1389 size=700x234
2026-12-03 20:12:46 UTC  CROP  P12 P12_c01.jpg scan_box=316,1746,529,1834 size=700x289
2026-12-03 20:12:46 UTC  CROP  P13 P13_c01.jpg scan_box=732,1711,1239,1857 size=700x202
2026-12-03 20:12:46 UTC  CROP  P14 P14_c01.jpg scan_box=760,1832,980,1936 size=700x331
2026-12-03 20:12:46 UTC  CROP  P17 P17_c01.jpg scan_box=302,2131,442,2251 size=700x600
2026-12-03 20:13:00 UTC  CROP  P05 P05_c02.jpg scan_box=225,766,649,863 size=700x160
2026-12-03 20:13:00 UTC  CROP  P09 P09_c03.jpg scan_box=264,1331,504,1443 size=700x327
2026-12-03 20:13:13 UTC  READINGS  places=10 letters=10 seen_sha256=d5a3b50c4591b3312c4f101d11666153feeafb729a40dd4109dce10313e070a0
2026-12-03 20:13:53 UTC  APPLY  places=10 changed=8 page_sha256=6b8247f861857fb70ab91c8f9603cbf5eac22ed50e4b17bb338f5f9685c6daac answers_sha256=7cdde622abf45c08d18a55e409ec9df1988f3f02cca6ac9e097462e4a10b8f45 unknown_commands=0
2026-12-03 20:13:53 UTC  DONE  all conditions hold
2026-12-03 20:18:49 UTC  DONE  all conditions hold
```
