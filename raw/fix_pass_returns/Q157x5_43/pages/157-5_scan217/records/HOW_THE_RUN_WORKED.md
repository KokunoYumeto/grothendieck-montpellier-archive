# How the run worked: Q157x5_43_157-5_217

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_43_157-5_217

Page: cote 157-5, scan 217. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:39 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=29
2026-12-03 15:32:13 UTC  CROP  P03 P03_c01.jpg scan_box=358,472,603,552 size=700x229
2026-12-03 15:32:14 UTC  CROP  P06 P06_c01.jpg scan_box=236,715,357,817 size=700x590
2026-12-03 15:32:14 UTC  CROP  P08 P08_c01.jpg scan_box=1490,648,1644,723 size=700x341
2026-12-03 15:32:14 UTC  CROP  P09 P09_c01.jpg scan_box=822,819,1119,941 size=700x288
2026-12-03 15:32:14 UTC  CROP  P12 P12_c01.jpg scan_box=1405,978,1653,1058 size=700x226
2026-12-03 15:32:15 UTC  CROP  P14 P14_c01.jpg scan_box=341,1193,537,1317 size=700x443
2026-12-03 15:32:15 UTC  CROP  P15 P15_c01.jpg scan_box=926,1140,1417,1248 size=700x154
2026-12-03 15:32:15 UTC  CROP  P16 P16_c01.jpg scan_box=680,1277,1064,1423 size=700x266
2026-12-03 15:32:15 UTC  CROP  P19 P19_c01.jpg scan_box=833,1406,1060,1483 size=700x237
2026-12-03 15:32:15 UTC  CROP  P22 P22_c01.jpg scan_box=1316,1543,1399,1607 size=700x540
2026-12-03 15:32:16 UTC  CROP  P23 P23_c01.jpg scan_box=820,1668,1042,1789 size=700x382
2026-12-03 15:32:16 UTC  CROP  P24 P24_c01.jpg scan_box=838,1827,1217,1938 size=700x205
2026-12-03 15:32:16 UTC  CROP  P28 P28_c01.jpg scan_box=799,2218,1072,2316 size=700x251
2026-12-03 15:32:16 UTC  CROP  P29 P29_c01.jpg scan_box=1230,2174,1498,2289 size=700x300
2026-12-03 15:32:16 UTC  CROP  P30 P30_c01.jpg scan_box=25,1944,289,2334 size=474x700 on=G05
2026-12-03 15:33:28 UTC  CROP  P06 P06_c02.jpg scan_box=668,1412,774,1501 size=700x588 on=G04
2026-12-03 15:33:28 UTC  CROP  P30 P30_c02.jpg scan_box=144,2000,289,2161 size=630x700 on=G05
2026-12-03 15:34:08 UTC  READINGS  places=15 letters=15 seen_sha256=03baa78592a7650b255f790a23b91bd96944977dc632228cf94120866e5014d7
2026-12-03 15:36:31 UTC  CROP  X01 X01_c01.jpg scan_box=791,493,1329,595 size=700x133 on=G02
2026-12-03 15:38:19 UTC  APPLY  places=15 changed=13 page_sha256=5492ba9a9635969390e7b9641593ee121e5bc946a53660f2c3b4b0b1dcf14a9a answers_sha256=9f07bcb04e7260063d8494d87dd408fc5f35ca2853e3b334564402f6b68bede0 unknown_commands=0
2026-12-03 15:38:19 UTC  DONE  all conditions hold
2026-12-03 16:06:34 UTC  DONE  all conditions hold
```
