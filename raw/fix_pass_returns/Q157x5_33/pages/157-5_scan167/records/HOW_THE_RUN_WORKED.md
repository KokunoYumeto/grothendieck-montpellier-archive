# How the run worked: Q157x5_33_157-5_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_33_157-5_167

Page: cote 157-5, scan 167. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 6 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:54:25 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=12
2026-12-03 15:55:05 UTC  CROP  P04 P04_c01.jpg scan_box=1166,485,1317,580 size=700x440
2026-12-03 15:55:05 UTC  CROP  P05 P05_c01.jpg scan_box=728,768,1092,876 size=700x208
2026-12-03 15:55:06 UTC  CROP  P09 P09_c01.jpg scan_box=1233,1755,1651,1860 size=700x176 on=G03
2026-12-03 15:55:06 UTC  CROP  P10 P10_c01.jpg scan_box=875,1888,1030,1987 size=700x447
2026-12-03 15:55:06 UTC  CROP  P11 P11_c01.jpg scan_box=1354,1830,1577,1952 size=700x383
2026-12-03 15:55:06 UTC  CROP  P12 P12_c01.jpg scan_box=937,2223,1007,2282 size=700x590
2026-12-03 15:55:07 UTC  CROP  P12 P12_c02.jpg scan_box=1307,2220,1441,2301 size=700x423
2026-12-03 15:55:54 UTC  READINGS  places=6 letters=6 seen_sha256=2b747478f0582419c26f7630b781de96be165b083058c0d8ff2156c71ad45704
2026-12-03 15:57:02 UTC  CROP  P12 P12_c03.jpg scan_box=1491,2222,1602,2330 size=700x681 on=G03
2026-12-03 15:57:02 UTC  CROP  X01 X01_c01.jpg scan_box=1293,759,1467,844 size=700x342 on=G02
2026-12-03 15:57:45 UTC  APPLY  places=6 changed=7 page_sha256=b8e89eeddd1cf66a35736fd797e18baf87448260c9a540405fb80e2eb7901c7e answers_sha256=a07c9f98070eb449678f426fc45eceabc3c003be9ee66d7043caf6c6fac1acc7 unknown_commands=0
2026-12-03 15:57:45 UTC  DONE  all conditions hold
```
