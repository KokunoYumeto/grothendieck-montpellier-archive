# How the run worked: Q137_14_137_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_14_137_066

Page: cote 137, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 14:24:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:19:18 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=18
2026-12-03 14:20:14 UTC  CROP  P01 P01_c01.jpg scan_box=291,42,383,147 size=613x700
2026-12-03 14:20:14 UTC  CROP  P02 P02_c01.jpg scan_box=602,64,702,142 size=700x546
2026-12-03 14:20:15 UTC  CROP  P03 P03_c01.jpg scan_box=1146,73,1277,141 size=700x363
2026-12-03 14:20:15 UTC  CROP  P04 P04_c01.jpg scan_box=530,255,1005,351 size=700x141
2026-12-03 14:20:15 UTC  CROP  P05 P05_c01.jpg scan_box=321,367,490,422 size=700x228
2026-12-03 14:20:15 UTC  CROP  P06 P06_c01.jpg scan_box=1060,320,1285,413 size=700x289
2026-12-03 14:20:15 UTC  CROP  P07 P07_c01.jpg scan_box=1301,340,1497,419 size=700x282
2026-12-03 14:20:15 UTC  CROP  P08 P08_c01.jpg scan_box=1055,393,1338,455 size=700x153
2026-12-03 14:20:16 UTC  CROP  P11 P11_c01.jpg scan_box=739,678,1362,814 size=700x153
2026-12-03 14:20:16 UTC  CROP  P13 P13_c01.jpg scan_box=620,920,849,992 size=700x220
2026-12-03 14:20:16 UTC  CROP  P14 P14_c01.jpg scan_box=841,915,1185,985 size=700x142
2026-12-03 14:20:16 UTC  CROP  P15 P15_c01.jpg scan_box=706,1029,938,1084 size=700x166
2026-12-03 14:20:16 UTC  CROP  P16 P16_c01.jpg scan_box=700,1186,955,1263 size=700x211
2026-12-03 14:20:16 UTC  CROP  P16 P16_c02.jpg scan_box=891,1309,1317,1387 size=700x128
2026-12-03 14:20:17 UTC  CROP  P17 P17_c01.jpg scan_box=669,1472,1150,1611 size=700x202
2026-12-03 14:20:17 UTC  CROP  P17 P17_c02.jpg scan_box=590,1691,1184,1851 size=700x189
2026-12-03 14:20:17 UTC  CROP  P18 P18_c01.jpg scan_box=609,1982,810,2079 size=700x338
2026-12-03 14:20:17 UTC  CROP  P18 P18_c02.jpg scan_box=971,1977,1134,2072 size=700x408
2026-12-03 14:21:44 UTC  READINGS  places=15 letters=28 seen_sha256=bb4fd768b937c772ca29e4ef43f6843c30157a486fcc56423aa828319d66e72b
2026-12-03 14:23:23 UTC  CROP  P16 P16_c03.jpg scan_box=852,1069,1155,1175 size=700x245
2026-12-03 14:23:23 UTC  CROP  X01 X01_c01.jpg scan_box=550,272,747,351 size=700x281 on=G01
2026-12-03 14:23:24 UTC  CROP  X03 X03_c01.jpg scan_box=896,725,1189,832 size=700x256 on=G02
2026-12-03 14:23:24 UTC  CROP  X04 X04_c01.jpg scan_box=317,919,560,981 size=700x179 on=G03
2026-12-03 14:24:47 UTC  APPLY  places=15 changed=12 page_sha256=1f41563505a57a39079e790ff227336ff6e024cc5615d137f300fd59a15995de answers_sha256=5e128d0df081e1c9c1b0af0fbc654c17338ba04592be545f35bf3bad1b8c5564 unknown_commands=0
2026-12-03 14:24:47 UTC  DONE  all conditions hold
```
