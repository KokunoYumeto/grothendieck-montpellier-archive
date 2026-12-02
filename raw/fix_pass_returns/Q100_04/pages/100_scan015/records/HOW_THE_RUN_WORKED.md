# How the run worked: Q100_04_100_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_04_100_015

Page: cote 100, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 10:00:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:16:44 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=21
2026-12-02 09:18:06 UTC  CROP  P01 P01_c01.jpg scan_box=554,358,886,540 size=700x384
2026-12-02 09:18:06 UTC  CROP  P02 P02_c01.jpg scan_box=1121,798,1394,872 size=700x190
2026-12-02 09:18:06 UTC  CROP  P03 P03_c01.jpg scan_box=1303,779,1639,862 size=700x173
2026-12-02 09:18:06 UTC  CROP  P04 P04_c01.jpg scan_box=27,952,223,1110 size=700x564
2026-12-02 09:18:06 UTC  CROP  P05 P05_c01.jpg scan_box=710,992,914,1068 size=700x261
2026-12-02 09:18:06 UTC  CROP  P06 P06_c01.jpg scan_box=1246,1045,1517,1122 size=700x199
2026-12-02 09:18:07 UTC  CROP  P07 P07_c01.jpg scan_box=871,1146,991,1213 size=700x391
2026-12-02 09:18:07 UTC  CROP  P08 P08_c01.jpg scan_box=633,1206,829,1278 size=700x257
2026-12-02 09:18:07 UTC  CROP  P09 P09_c01.jpg scan_box=889,1188,1080,1278 size=700x330
2026-12-02 09:18:07 UTC  CROP  P10 P10_c01.jpg scan_box=389,1319,598,1404 size=700x285
2026-12-02 09:18:07 UTC  CROP  P12 P12_c01.jpg scan_box=1464,1241,1709,1333 size=700x263
2026-12-02 09:18:07 UTC  CROP  P13 P13_c01.jpg scan_box=927,1509,1414,1614 size=700x151
2026-12-02 09:18:07 UTC  CROP  P14 P14_c01.jpg scan_box=612,1622,1213,1722 size=700x116
2026-12-02 09:18:08 UTC  CROP  P15 P15_c01.jpg scan_box=274,1719,780,1826 size=700x148
2026-12-02 09:18:08 UTC  CROP  P19 P19_c01.jpg scan_box=1063,2040,1171,2100 size=700x389
2026-12-02 09:18:08 UTC  CROP  P20 P20_c01.jpg scan_box=322,2138,726,2206 size=700x118
2026-12-02 09:18:08 UTC  CROP  P22 P22_c01.jpg scan_box=9,1103,397,1637 size=509x700 on=G03
2026-12-02 09:18:08 UTC  CROP  P23 P23_c01.jpg scan_box=6,1625,338,2210 size=397x700 on=G03
2026-12-02 09:19:14 UTC  CROP  P22 P22_c02.jpg scan_box=26,538,259,818 size=582x700 on=G01
2026-12-02 09:19:14 UTC  CROP  P20 P20_c02.jpg scan_box=1449,2040,1584,2100 size=700x311
2026-12-02 09:19:15 UTC  CROP  P21 P21_c01.jpg scan_box=1420,2122,1530,2184 size=700x395
2026-12-02 09:20:15 UTC  READINGS  places=21 letters=38 seen_sha256=683d41dd3600edfd416a4b6d33cd64368713a1f892b2552747e4e7fbee4c29b8
2026-12-02 09:21:54 UTC  CROP  P10 P10_c02.jpg scan_box=229,1314,469,1415 size=700x295
2026-12-02 09:21:54 UTC  CROP  P12 P12_c02.jpg scan_box=374,1415,532,1504 size=700x394
2026-12-02 09:23:27 UTC  APPLY  places=21 changed=6 page_sha256=be938b24efe10c4bf243e87d385f596a1ceb7c14fccd9fdcde0c0ac5a02d57a1 answers_sha256=95d3f6fe005abc6efe2c9983299238a102038778d4d9bdf223040a46f2745d04 unknown_commands=0
2026-12-02 09:23:28 UTC  DONE  all conditions hold
2026-12-02 09:57:33 UTC  DONE  all conditions hold
2026-12-02 10:00:45 UTC  DONE  all conditions hold
```
