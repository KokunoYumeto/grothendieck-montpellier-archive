# How the run worked: Q157x2_03_157-2_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_03_157-2_014

Page: cote 157-2, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 18:45:57 UTC.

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
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:42:15 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=15
2026-12-03 18:42:57 UTC  CROP  P01 P01_c01.jpg scan_box=312,45,530,132 size=700x279
2026-12-03 18:42:57 UTC  CROP  P02 P02_c01.jpg scan_box=929,36,1153,128 size=700x288
2026-12-03 18:42:58 UTC  CROP  P04 P04_c01.jpg scan_box=1180,687,1664,779 size=700x133 on=page.jpg
2026-12-03 18:42:58 UTC  CROP  P05 P05_c01.jpg scan_box=729,830,1113,928 size=700x179
2026-12-03 18:42:58 UTC  CROP  P07 P07_c01.jpg scan_box=1450,953,1552,1027 size=700x508
2026-12-03 18:42:58 UTC  CROP  P08 P08_c01.jpg scan_box=573,1186,842,1282 size=700x250
2026-12-03 18:42:58 UTC  CROP  P09 P09_c01.jpg scan_box=714,1356,1303,1490 size=700x159
2026-12-03 18:42:58 UTC  CROP  P11 P11_c01.jpg scan_box=510,1731,900,1877 size=700x262
2026-12-03 18:42:59 UTC  CROP  P12 P12_c01.jpg scan_box=532,2100,615,2190 size=646x700
2026-12-03 18:42:59 UTC  CROP  P12 P12_c02.jpg scan_box=834,2089,949,2152 size=700x383
2026-12-03 18:42:59 UTC  CROP  P12 P12_c03.jpg scan_box=1219,2041,1384,2132 size=700x386
2026-12-03 18:42:59 UTC  CROP  P15 P15_c01.jpg scan_box=1402,2159,1525,2232 size=700x415
2026-12-03 18:44:11 UTC  CROP  X01 X01_c01.jpg scan_box=1083,2173,1232,2232 size=700x277 on=G05
2026-12-03 18:44:25 UTC  READINGS  places=10 letters=10 seen_sha256=1c6a707c1c20dcacc76150a8378c7fec8bacbf66f6b77964d0e305e3bbab95aa
2026-12-03 18:45:56 UTC  APPLY  places=10 changed=6 page_sha256=6b965b615e96d29a6be3633643cbe5eeec27d13cd1eb49c2664d862117499fb8 answers_sha256=111d303d4706e1eb1b09fae7fe0b6c7d956c60a382d4fd8888c88aaedf4ee592 unknown_commands=0
2026-12-03 18:45:57 UTC  DONE  all conditions hold
```
