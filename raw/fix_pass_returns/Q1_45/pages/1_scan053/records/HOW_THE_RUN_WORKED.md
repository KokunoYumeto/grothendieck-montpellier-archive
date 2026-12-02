# How the run worked: Q1_45_1_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_45_1_053

Page: cote 1, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 17 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 25 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 29 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:31 UTC  PLACES  places=37 pictures=7 his=6 placed_by_map=42
2026-12-02 08:23:14 UTC  CROP  P02 P02_c01.jpg scan_box=1181,43,1358,115 size=700x285
2026-12-02 08:23:14 UTC  CROP  P04 P04_c01.jpg scan_box=1026,116,1234,184 size=700x229
2026-12-02 08:23:14 UTC  CROP  P05 P05_c01.jpg scan_box=1107,86,1465,154 size=700x133
2026-12-02 08:23:14 UTC  CROP  P06 P06_c01.jpg scan_box=339,164,588,218 size=700x152
2026-12-02 08:23:14 UTC  CROP  P07 P07_c01.jpg scan_box=788,157,1024,219 size=700x184
2026-12-02 08:23:14 UTC  CROP  P08 P08_c01.jpg scan_box=1017,166,1251,219 size=700x159
2026-12-02 08:23:15 UTC  CROP  P10 P10_c01.jpg scan_box=259,201,785,257 size=700x75
2026-12-02 08:23:15 UTC  CROP  P11 P11_c01.jpg scan_box=683,279,1249,344 size=700x80
2026-12-02 08:23:15 UTC  CROP  P12 P12_c01.jpg scan_box=254,322,859,399 size=700x89
2026-12-02 08:23:15 UTC  CROP  P16 P16_c01.jpg scan_box=933,405,1068,457 size=700x270
2026-12-02 08:23:15 UTC  CROP  P17 P17_c01.jpg scan_box=1091,431,1292,495 size=700x223
2026-12-02 08:23:15 UTC  CROP  P17 P17_c02.jpg scan_box=1398,434,1650,493 size=700x164
2026-12-02 08:23:16 UTC  CROP  P18 P18_c01.jpg scan_box=582,550,797,636 size=700x280
2026-12-02 08:23:16 UTC  CROP  P19 P19_c01.jpg scan_box=901,579,1121,649 size=700x223
2026-12-02 08:23:16 UTC  CROP  P20 P20_c01.jpg scan_box=317,659,573,748 size=700x243
2026-12-02 08:23:16 UTC  CROP  P21 P21_c01.jpg scan_box=711,752,999,826 size=700x180
2026-12-02 08:23:16 UTC  CROP  P22 P22_c01.jpg scan_box=1006,820,1667,890 size=700x74
2026-12-02 08:23:16 UTC  CROP  P24 P24_c01.jpg scan_box=1408,873,1560,934 size=700x281
2026-12-02 08:23:16 UTC  CROP  P25 P25_c01.jpg scan_box=1111,952,1243,1017 size=700x345
2026-12-02 08:23:17 UTC  CROP  P26 P26_c01.jpg scan_box=548,997,812,1088 size=700x241
2026-12-02 08:23:17 UTC  CROP  P27 P27_c01.jpg scan_box=1320,1035,1463,1092 size=700x279
2026-12-02 08:23:17 UTC  CROP  P28 P28_c01.jpg scan_box=338,1171,484,1286 size=700x551
2026-12-02 08:23:17 UTC  CROP  P28 P28_c02.jpg scan_box=1296,1188,1670,1270 size=700x153 on=G04
2026-12-02 08:23:17 UTC  CROP  P30 P30_c01.jpg scan_box=1014,1377,1370,1493 size=700x228
2026-12-02 08:23:17 UTC  CROP  P32 P32_c01.jpg scan_box=619,1517,1100,1613 size=700x140
2026-12-02 08:23:18 UTC  CROP  P33 P33_c01.jpg scan_box=286,1587,452,1704 size=700x493 on=G05
2026-12-02 08:23:18 UTC  CROP  P34 P34_c01.jpg scan_box=661,1620,884,1696 size=700x239 on=G05
2026-12-02 08:23:18 UTC  CROP  P35 P35_c01.jpg scan_box=859,1583,1444,1654 size=700x85 on=G05
2026-12-02 08:23:18 UTC  CROP  P36 P36_c01.jpg scan_box=1230,1649,1550,1721 size=700x158
2026-12-02 08:23:18 UTC  CROP  P37 P37_c01.jpg scan_box=1139,1700,1666,1840 size=700x186
2026-12-02 08:23:18 UTC  CROP  P38 P38_c01.jpg scan_box=823,1844,1220,1901 size=700x101
2026-12-02 08:23:19 UTC  CROP  P39 P39_c01.jpg scan_box=1093,1924,1346,2002 size=700x216
2026-12-02 08:23:19 UTC  CROP  P40 P40_c01.jpg scan_box=467,1984,827,2045 size=700x119
2026-12-02 08:23:19 UTC  CROP  P42 P42_c01.jpg scan_box=708,2083,1098,2132 size=700x88
2026-12-02 08:23:19 UTC  CROP  P42 P42_c02.jpg scan_box=1132,2082,1370,2130 size=700x141
2026-12-02 08:23:19 UTC  CROP  P43 P43_c01.jpg scan_box=95,912,199,1053 size=516x700 on=page.jpg
2026-12-02 08:23:20 UTC  CROP  P46 P46_c01.jpg scan_box=57,1923,482,2137 size=700x352 on=page.jpg
2026-12-02 08:24:05 UTC  CROP  P44 P44_c01.jpg scan_box=38,206,306,679 size=397x700 on=page.jpg
2026-12-02 08:24:06 UTC  CROP  P45 P45_c01.jpg scan_box=53,1553,394,1882 size=700x675 on=page.jpg
2026-12-02 08:24:06 UTC  CROP  P46 P46_c02.jpg scan_box=301,1927,608,2099 size=700x392 on=page.jpg
2026-12-02 08:24:06 UTC  CROP  P05 P05_c02.jpg scan_box=1273,112,1332,149 size=700x439
2026-12-02 08:25:18 UTC  READINGS  places=37 letters=73 seen_sha256=ff42d33774ef39694c9ae8f6be79292c4c54e4a3b51b346ad2c825367aa3abb0
2026-12-02 08:28:17 UTC  CROP  P30 P30_c02.jpg scan_box=1080,1471,1196,1532 size=700x368
2026-12-02 08:28:17 UTC  CROP  P38 P38_c02.jpg scan_box=913,1843,1051,1898 size=700x279
2026-12-02 08:28:17 UTC  CROP  P05 P05_c03.jpg scan_box=1333,91,1441,151 size=700x389
2026-12-02 08:30:57 UTC  APPLY  places=37 changed=5 page_sha256=e708a9ad40583d854e7c577a5c5942b448a697ea0d416cd7e8f1c23cd6c07a32 answers_sha256=fd63856adf2173298c3ea2ace9223c9993395579a8e5d496f2011559ae0b9ef9 unknown_commands=0
2026-12-02 08:30:57 UTC  DONE  all conditions hold
2026-12-02 08:49:46 UTC  DONE  all conditions hold
2026-12-02 08:55:15 UTC  DONE  all conditions hold
```
