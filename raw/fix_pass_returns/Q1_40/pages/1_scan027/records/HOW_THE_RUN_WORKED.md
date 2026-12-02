# How the run worked: Q1_40_1_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_40_1_027

Page: cote 1, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:25:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:14:28 UTC  PLACES  places=20 pictures=7 his=3 placed_by_map=29
2026-12-02 09:15:31 UTC  CROP  P01 P01_c01.jpg scan_box=367,24,1013,93 size=700x75
2026-12-02 09:15:31 UTC  CROP  P05 P05_c01.jpg scan_box=775,546,1004,629 size=700x254
2026-12-02 09:15:31 UTC  CROP  P06 P06_c01.jpg scan_box=830,537,992,598 size=700x264
2026-12-02 09:15:31 UTC  CROP  P07 P07_c01.jpg scan_box=267,674,618,752 size=700x156
2026-12-02 09:15:31 UTC  CROP  P10 P10_c01.jpg scan_box=1179,753,1504,838 size=700x183
2026-12-02 09:15:32 UTC  CROP  P12 P12_c01.jpg scan_box=737,978,1061,1107 size=700x279
2026-12-02 09:15:32 UTC  CROP  P12 P12_c02.jpg scan_box=1237,938,1468,1021 size=700x252
2026-12-02 09:15:32 UTC  CROP  P13 P13_c01.jpg scan_box=868,1119,1032,1202 size=700x354
2026-12-02 09:15:32 UTC  CROP  P15 P15_c01.jpg scan_box=630,1204,879,1279 size=700x211
2026-12-02 09:15:32 UTC  CROP  P18 P18_c01.jpg scan_box=732,1354,962,1450 size=700x292
2026-12-02 09:15:32 UTC  CROP  P19 P19_c01.jpg scan_box=978,1522,1173,1618 size=700x345
2026-12-02 09:15:32 UTC  CROP  P19 P19_c02.jpg scan_box=983,1697,1196,1806 size=700x358
2026-12-02 09:15:33 UTC  CROP  P22 P22_c01.jpg scan_box=685,1879,1106,1979 size=700x166
2026-12-02 09:15:33 UTC  CROP  P22 P22_c02.jpg scan_box=683,1995,1160,2101 size=700x156
2026-12-02 09:15:33 UTC  CROP  P25 P25_c01.jpg scan_box=1118,2272,1424,2377 size=700x240
2026-12-02 09:15:33 UTC  CROP  P28 P28_c01.jpg scan_box=1118,2434,1321,2520 size=700x297
2026-12-02 09:15:33 UTC  CROP  P29 P29_c01.jpg scan_box=396,2516,612,2579 size=700x204
2026-12-02 09:15:33 UTC  CROP  P34 P34_c01.jpg scan_box=25,930,309,1136 size=700x508 on=page.jpg
2026-12-02 09:15:34 UTC  CROP  P34 P34_c02.jpg scan_box=30,1320,386,1680 size=692x700 on=page.jpg
2026-12-02 09:15:34 UTC  CROP  P35 P35_c01.jpg scan_box=34,1620,377,2319 size=343x700 on=page.jpg
2026-12-02 09:15:34 UTC  CROP  X01 X01_c01.jpg scan_box=936,174,1265,281 size=700x228 on=G01
2026-12-02 09:16:57 UTC  READINGS  places=20 letters=39 seen_sha256=9ba5221895a4a77af2b4b0de0104f747cbed4406592c96c2114064038f1b4a9d
2026-12-02 09:18:05 UTC  CROP  X01 X01_c02.jpg scan_box=816,833,903,916 size=700x668 on=G02
2026-12-02 09:18:05 UTC  CROP  X02 X02_c01.jpg scan_box=25,1976,210,2302 size=397x700 on=page.jpg
2026-12-02 09:18:06 UTC  CROP  P12 P12_c03.jpg scan_box=891,909,1220,1013 size=700x221
2026-12-02 09:18:06 UTC  CROP  P19 P19_c03.jpg scan_box=1168,1437,1460,1564 size=700x304
2026-12-02 09:22:55 UTC  APPLY  places=20 changed=13 page_sha256=d0c3424da9367e91309d86db673906980f8b34e2e25f42ba551f600e49a32771 answers_sha256=d369962e8a9adb8f262f311afc3cc35198b1dff4c6896072eec70bcb6a768525 unknown_commands=0
2026-12-02 09:22:56 UTC  DONE  all conditions hold
2026-12-02 09:25:30 UTC  DONE  all conditions hold
```
