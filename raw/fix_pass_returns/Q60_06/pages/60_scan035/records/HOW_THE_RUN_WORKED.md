# How the run worked: Q60_06_60_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_06_60_035

Page: cote 60, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 13:48:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:15:57 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=11
2026-12-02 13:17:18 UTC  CROP  P01 P01_c01.jpg scan_box=157,121,268,255 size=580x700
2026-12-02 13:17:18 UTC  CROP  P01 P01_c02.jpg scan_box=409,96,592,206 size=700x421
2026-12-02 13:17:19 UTC  CROP  P02 P02_c01.jpg scan_box=149,285,271,412 size=672x700
2026-12-02 13:17:19 UTC  CROP  P03 P03_c01.jpg scan_box=161,474,368,563 size=700x301
2026-12-02 13:17:19 UTC  CROP  P03 P03_c02.jpg scan_box=553,427,984,548 size=700x197
2026-12-02 13:17:19 UTC  CROP  P04 P04_c01.jpg scan_box=1010,400,1582,572 size=700x210 on=page.jpg
2026-12-02 13:17:19 UTC  CROP  P05 P05_c01.jpg scan_box=887,669,1115,808 size=700x427
2026-12-02 13:17:20 UTC  CROP  P06 P06_c01.jpg scan_box=190,933,739,1063 size=700x166 on=page.jpg
2026-12-02 13:17:20 UTC  CROP  P07 P07_c01.jpg scan_box=202,1108,663,1246 size=700x210 on=page.jpg
2026-12-02 13:17:20 UTC  CROP  P07 P07_c02.jpg scan_box=705,1114,895,1225 size=700x409
2026-12-02 13:17:20 UTC  CROP  P08 P08_c01.jpg scan_box=534,1216,955,1345 size=700x214
2026-12-02 13:17:20 UTC  CROP  P08 P08_c02.jpg scan_box=990,1218,1311,1333 size=700x251
2026-12-02 13:17:20 UTC  CROP  P09 P09_c01.jpg scan_box=583,1334,1044,1519 size=700x281
2026-12-02 13:17:21 UTC  CROP  P10 P10_c01.jpg scan_box=1279,1290,1579,1368 size=700x182
2026-12-02 13:17:21 UTC  CROP  P11 P11_c01.jpg scan_box=1211,1370,1560,1466 size=700x193
2026-12-02 13:17:21 UTC  CROP  P12 P12_c01.jpg scan_box=1449,1437,1581,1529 size=700x488
2026-12-02 13:17:21 UTC  CROP  P13 P13_c01.jpg scan_box=451,1626,1042,1767 size=700x167
2026-12-02 13:17:21 UTC  CROP  P13 P13_c02.jpg scan_box=1105,1596,1667,1750 size=700x192
2026-12-02 13:17:21 UTC  CROP  P13 P13_c03.jpg scan_box=692,1783,1280,1886 size=700x123
2026-12-02 13:17:22 UTC  CROP  P14 P14_c01.jpg scan_box=1308,1947,1576,2017 size=700x183 on=G03
2026-12-02 13:17:22 UTC  CROP  P15 P15_c01.jpg scan_box=1294,2024,1664,2105 size=700x153 on=G03
2026-12-02 13:19:27 UTC  READINGS  places=15 letters=30 seen_sha256=303cc92b80147702b461077f37f653451d1a41f4cdfad1b116dd422d3f2ba7e7
2026-12-02 13:20:42 UTC  CROP  P09 P09_c02.jpg scan_box=874,1341,1055,1432 size=700x352
2026-12-02 13:20:43 UTC  CROP  X01 X01_c01.jpg scan_box=401,1057,789,1142 size=700x153 on=G02
2026-12-02 13:23:36 UTC  APPLY  places=15 changed=11 page_sha256=f5f5acad0042152166b6cb91ad0931aa069408ee966aefb124da2a9ba9a4a24c answers_sha256=49763d56e2f121911facf9750582938fcbecc4b52f653643d713ada64a75ce30 unknown_commands=0
2026-12-02 13:23:36 UTC  DONE  all conditions hold
2026-12-02 13:48:15 UTC  DONE  all conditions hold
```
