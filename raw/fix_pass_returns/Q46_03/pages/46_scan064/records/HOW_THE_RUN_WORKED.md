# How the run worked: Q46_03_46_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_03_46_064

Page: cote 46, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:42 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=17
2026-12-03 15:23:32 UTC  CROP  P01 P01_c01.jpg scan_box=543,265,691,345 size=700x378
2026-12-03 15:23:32 UTC  CROP  P02 P02_c01.jpg scan_box=306,362,455,441 size=700x371
2026-12-03 15:23:32 UTC  CROP  P06 P06_c01.jpg scan_box=1495,575,1588,646 size=700x534
2026-12-03 15:23:32 UTC  CROP  P07 P07_c01.jpg scan_box=962,761,1207,835 size=700x211
2026-12-03 15:23:33 UTC  CROP  P08 P08_c01.jpg scan_box=895,1124,1053,1195 size=700x315
2026-12-03 15:23:33 UTC  CROP  P08 P08_c02.jpg scan_box=624,1055,801,1139 size=700x332
2026-12-03 15:23:33 UTC  CROP  P09 P09_c01.jpg scan_box=576,1138,899,1261 size=700x267
2026-12-03 15:23:34 UTC  CROP  P10 P10_c01.jpg scan_box=1076,1189,1238,1256 size=700x290
2026-12-03 15:23:34 UTC  CROP  P11 P11_c01.jpg scan_box=1438,1268,1586,1333 size=700x307
2026-12-03 15:23:34 UTC  CROP  P12 P12_c01.jpg scan_box=972,1468,1283,1556 size=700x198
2026-12-03 15:23:35 UTC  CROP  P15 P15_c01.jpg scan_box=1006,1860,1278,1948 size=700x226
2026-12-03 15:23:35 UTC  CROP  P16 P16_c01.jpg scan_box=1102,1973,1360,2041 size=700x184
2026-12-03 15:23:35 UTC  CROP  P17 P17_c01.jpg scan_box=915,2067,1011,2130 size=700x459
2026-12-03 15:24:37 UTC  READINGS  places=12 letters=21 seen_sha256=37c12d483e0032cf8abba81b0d13a3774b5954d693c54cd40843e1148ba50409
2026-12-03 15:25:45 UTC  CROP  P01 P01_c02.jpg scan_box=964,350,1180,441 size=700x295
2026-12-03 15:26:22 UTC  CROP  P17 P17_c02.jpg scan_box=557,1763,802,1842 size=700x226 on=G04
2026-12-03 15:27:24 UTC  APPLY  places=12 changed=7 page_sha256=93d4004cca8fa5553d64c3fb94aeb9ec092149c3e5c1b453932fed3418c4722b answers_sha256=da2f0cfdb736d8d4185b7a49c6d17be78570b8eeedd97106bc5d6aa15c0a9eab unknown_commands=0
2026-12-03 15:27:25 UTC  DONE  all conditions hold
```
