# How the run worked: P79_32_79_284

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_32_79_284

Page: cote 79, scan 284. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:11:15 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=2
2026-12-02 08:12:20 UTC  CROP  P01 P01_c01.jpg scan_box=251,15,594,351 size=700x686 on=page.jpg
2026-12-02 08:12:21 UTC  CROP  P02 P02_c01.jpg scan_box=1042,357,1296,477 size=700x331
2026-12-02 08:12:21 UTC  CROP  P02 P02_c02.jpg scan_box=1039,469,1509,621 size=700x226
2026-12-02 08:12:21 UTC  CROP  P03 P03_c01.jpg scan_box=414,678,763,960 size=700x566
2026-12-02 08:12:21 UTC  CROP  P04 P04_c01.jpg scan_box=568,674,654,750 size=700x619
2026-12-02 08:12:21 UTC  CROP  P05 P05_c01.jpg scan_box=1109,1186,1218,1307 size=631x700
2026-12-02 08:12:21 UTC  CROP  P06 P06_c01.jpg scan_box=1337,1372,1549,1474 size=700x337
2026-12-02 08:12:21 UTC  CROP  P06 P06_c02.jpg scan_box=1140,1405,1334,1533 size=700x462
2026-12-02 08:12:22 UTC  CROP  P07 P07_c01.jpg scan_box=1024,1498,1499,1750 size=700x371 on=page.jpg
2026-12-02 08:12:22 UTC  CROP  P02 P02_c03.jpg scan_box=1010,772,1460,1070 size=700x464
2026-12-02 08:12:50 UTC  READINGS  places=7 letters=14 seen_sha256=a03868a47781c2fa12edf684797a0cceaf3b024df470b81377c0f9ff6b2126fb
2026-12-02 08:13:36 UTC  CROP  X01 X01_c01.jpg scan_box=564,674,913,758 size=700x168 on=G02
2026-12-02 08:15:23 UTC  APPLY  places=7 changed=2 page_sha256=bd95af75711bd8cf7cc2a38f13f3a266f5e415fa9385674c622a58e86ef3a89e answers_sha256=1863a0e489dffc1168ce17905e6940cf15024b2544f8f2c997fdfed9537ebcff unknown_commands=0
2026-12-02 08:15:23 UTC  DONE  all conditions hold
2026-12-02 08:31:36 UTC  DONE  all conditions hold
```
