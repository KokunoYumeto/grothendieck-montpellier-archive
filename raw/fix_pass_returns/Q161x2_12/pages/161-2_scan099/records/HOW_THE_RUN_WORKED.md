# How the run worked: Q161x2_12_161-2_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_12_161-2_099

Page: cote 161-2, scan 99. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 8 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:26:42 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=30
2026-12-02 08:27:57 UTC  CROP  P02 P02_c01.jpg scan_box=1164,86,1618,235 size=700x230
2026-12-02 08:27:57 UTC  CROP  P02 P02_c02.jpg scan_box=993,179,1159,252 size=700x308
2026-12-02 08:27:57 UTC  CROP  P03 P03_c01.jpg scan_box=1001,290,1298,439 size=700x351
2026-12-02 08:27:57 UTC  CROP  P05 P05_c01.jpg scan_box=1120,456,1588,538 size=700x123
2026-12-02 08:27:57 UTC  CROP  P06 P06_c01.jpg scan_box=426,708,488,767 size=700x666
2026-12-02 08:27:57 UTC  CROP  P08 P08_c01.jpg scan_box=1288,742,1385,803 size=700x440
2026-12-02 08:27:57 UTC  CROP  P09 P09_c01.jpg scan_box=226,818,525,874 size=700x131
2026-12-02 08:27:58 UTC  CROP  P10 P10_c01.jpg scan_box=875,845,1334,945 size=700x153
2026-12-02 08:27:58 UTC  CROP  P11 P11_c01.jpg scan_box=500,955,761,1029 size=700x198
2026-12-02 08:27:58 UTC  CROP  P12 P12_c01.jpg scan_box=1093,953,1304,1033 size=700x265
2026-12-02 08:27:58 UTC  CROP  P13 P13_c01.jpg scan_box=1352,943,1638,1023 size=700x196
2026-12-02 08:27:58 UTC  CROP  P15 P15_c01.jpg scan_box=942,1021,1185,1098 size=700x222
2026-12-02 08:27:58 UTC  CROP  P16 P16_c01.jpg scan_box=499,1119,723,1183 size=700x200
2026-12-02 08:27:59 UTC  CROP  P18 P18_c01.jpg scan_box=591,1337,776,1449 size=700x424
2026-12-02 08:27:59 UTC  CROP  P20 P20_c01.jpg scan_box=1115,1510,1367,1573 size=700x175
2026-12-02 08:27:59 UTC  CROP  P21 P21_c01.jpg scan_box=277,1716,435,1778 size=700x275
2026-12-02 08:27:59 UTC  CROP  P22 P22_c01.jpg scan_box=1310,1674,1567,1775 size=700x275
2026-12-02 08:27:59 UTC  CROP  P26 P26_c01.jpg scan_box=1261,1840,1570,1916 size=700x172
2026-12-02 08:27:59 UTC  CROP  P27 P27_c01.jpg scan_box=530,1917,643,1982 size=700x403
2026-12-02 08:27:59 UTC  CROP  P28 P28_c01.jpg scan_box=660,1973,1127,2065 size=700x138
2026-12-02 08:28:00 UTC  CROP  P30 P30_c01.jpg scan_box=567,2118,869,2206 size=700x204
2026-12-02 08:28:00 UTC  CROP  P31 P31_c01.jpg scan_box=1122,1242,1672,1567 size=700x414
2026-12-02 08:28:00 UTC  CROP  P32 P32_c01.jpg scan_box=874,1505,1672,1734 size=700x201
2026-12-02 08:28:00 UTC  CROP  P33 P33_c01.jpg scan_box=11,1203,228,1815 size=248x700
2026-12-02 08:28:00 UTC  CROP  P33 P33_c02.jpg scan_box=23,684,228,1223 size=266x700
2026-12-02 08:28:00 UTC  CROP  P34 P34_c01.jpg scan_box=7,1803,298,2171 size=554x700
2026-12-02 08:28:38 UTC  CROP  P31 P31_c02.jpg scan_box=1364,1326,1667,1473 size=700x340 on=G04
2026-12-02 08:28:38 UTC  CROP  P32 P32_c02.jpg scan_box=1146,1572,1655,1724 size=700x209 on=G05
2026-12-02 08:28:38 UTC  CROP  P33 P33_c03.jpg scan_box=139,1184,232,1784 size=108x700
2026-12-02 08:30:46 UTC  READINGS  places=24 letters=47 seen_sha256=86607665afabffff712e702578767ea734783325f6fb214aae28f8a7fcd4e719
2026-12-02 08:32:19 UTC  CROP  X01 X01_c01.jpg scan_box=751,61,825,115 size=700x511 on=G01
2026-12-02 08:34:50 UTC  APPLY  places=24 changed=12 page_sha256=44738d14dfec7493b2c9e88b0fb13370c472528a7275f24c80f01abe3be53afb answers_sha256=c1fb4226b6a57fe8c5cedf49519e18cc16b6688cfba0d5adfce358eb44909099 unknown_commands=0
2026-12-02 08:34:50 UTC  DONE  all conditions hold
2026-12-02 09:03:47 UTC  DONE  all conditions hold
```
