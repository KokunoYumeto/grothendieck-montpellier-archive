# How the run worked: Q63_04_63_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_04_63_099

Page: cote 63, scan 99. Written by tools/done.py from out/progress.log, 2026-12-03 08:35:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 6 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 25 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 23 |

Changed without a close-up: X04 (none (G03 x0.61)).

## The log

```
2026-12-03 08:17:29 UTC  PLACES  places=37 pictures=4 his=0 placed_by_map=62
2026-12-03 08:19:57 UTC  CROP  P03 P03_c01.jpg scan_box=1020,141,1424,259 size=700x204
2026-12-03 08:19:57 UTC  CROP  P04 P04_c01.jpg scan_box=150,246,215,303 size=700x614
2026-12-03 08:19:57 UTC  CROP  P05 P05_c01.jpg scan_box=82,302,144,363 size=700x689
2026-12-03 08:19:57 UTC  CROP  P08 P08_c01.jpg scan_box=92,396,758,454 size=700x61
2026-12-03 08:19:58 UTC  CROP  P11 P11_c01.jpg scan_box=226,527,571,571 size=700x89
2026-12-03 08:19:58 UTC  CROP  P13 P13_c01.jpg scan_box=762,539,1055,577 size=700x91
2026-12-03 08:19:58 UTC  CROP  P20 P20_c01.jpg scan_box=1169,655,1497,708 size=700x113
2026-12-03 08:19:58 UTC  CROP  P24 P24_c01.jpg scan_box=1404,837,1661,905 size=700x185
2026-12-03 08:19:58 UTC  CROP  P25 P25_c01.jpg scan_box=480,931,762,997 size=700x164
2026-12-03 08:19:58 UTC  CROP  P26 P26_c01.jpg scan_box=235,997,511,1087 size=700x228
2026-12-03 08:19:59 UTC  CROP  P29 P29_c01.jpg scan_box=168,1358,370,1436 size=700x270
2026-12-03 08:19:59 UTC  CROP  P33 P33_c01.jpg scan_box=343,1448,507,1517 size=700x295
2026-12-03 08:19:59 UTC  CROP  P35 P35_c01.jpg scan_box=1066,1452,1340,1517 size=700x166
2026-12-03 08:19:59 UTC  CROP  P36 P36_c01.jpg scan_box=1392,1439,1592,1508 size=700x242
2026-12-03 08:19:59 UTC  CROP  P38 P38_c01.jpg scan_box=719,1592,969,1659 size=700x188
2026-12-03 08:19:59 UTC  CROP  P40 P40_c01.jpg scan_box=924,1630,1071,1700 size=700x333
2026-12-03 08:19:59 UTC  CROP  P41 P41_c01.jpg scan_box=229,1711,433,1776 size=700x223
2026-12-03 08:20:00 UTC  CROP  P42 P42_c01.jpg scan_box=432,1688,771,1759 size=700x147
2026-12-03 08:20:00 UTC  CROP  P43 P43_c01.jpg scan_box=858,1679,1000,1754 size=700x370
2026-12-03 08:20:00 UTC  CROP  P44 P44_c01.jpg scan_box=244,1764,500,1827 size=700x172
2026-12-03 08:20:00 UTC  CROP  P45 P45_c01.jpg scan_box=628,1744,703,1812 size=700x635
2026-12-03 08:20:00 UTC  CROP  P46 P46_c01.jpg scan_box=463,1803,736,1878 size=700x192
2026-12-03 08:20:00 UTC  CROP  P47 P47_c01.jpg scan_box=1018,1741,1159,1832 size=700x452
2026-12-03 08:20:00 UTC  CROP  P48 P48_c01.jpg scan_box=523,1856,743,1934 size=700x248
2026-12-03 08:20:01 UTC  CROP  P50 P50_c01.jpg scan_box=980,1843,1074,1898 size=700x410
2026-12-03 08:20:01 UTC  CROP  P51 P51_c01.jpg scan_box=279,1929,411,2007 size=700x414
2026-12-03 08:20:01 UTC  CROP  P52 P52_c01.jpg scan_box=427,1897,573,1974 size=700x369
2026-12-03 08:20:01 UTC  CROP  P53 P53_c01.jpg scan_box=977,1920,1152,1984 size=700x256
2026-12-03 08:20:01 UTC  CROP  P54 P54_c01.jpg scan_box=1259,1846,1611,1942 size=700x191
2026-12-03 08:20:01 UTC  CROP  P55 P55_c01.jpg scan_box=1016,1965,1424,2030 size=700x112
2026-12-03 08:20:02 UTC  CROP  P56 P56_c01.jpg scan_box=290,2024,629,2093 size=700x142
2026-12-03 08:20:02 UTC  CROP  P58 P58_c01.jpg scan_box=780,2010,1015,2126 size=700x346
2026-12-03 08:20:02 UTC  CROP  P59 P59_c01.jpg scan_box=1288,2039,1451,2097 size=700x249
2026-12-03 08:20:02 UTC  CROP  P60 P60_c01.jpg scan_box=1036,2080,1208,2130 size=700x203
2026-12-03 08:20:02 UTC  CROP  P62 P62_c01.jpg scan_box=1278,2080,1355,2127 size=700x427
2026-12-03 08:20:02 UTC  CROP  P63 P63_c01.jpg scan_box=11,1501,308,1832 size=628x700
2026-12-03 08:20:03 UTC  CROP  P63 P63_c02.jpg scan_box=11,1797,330,2113 size=700x693
2026-12-03 08:20:03 UTC  CROP  P64 P64_c01.jpg scan_box=287,1074,607,1231 size=700x343 on=G03
2026-12-03 08:22:06 UTC  CROP  P33 P33_c02.jpg scan_box=465,1453,543,1522 size=700x619
2026-12-03 08:22:07 UTC  CROP  P55 P55_c02.jpg scan_box=1262,1909,1399,1969 size=700x307
2026-12-03 08:24:29 UTC  READINGS  places=37 letters=73 seen_sha256=58d2410e6c694400ca3f7b06ca47c196d3a31326e52a55c324fed6cdf676285d
2026-12-03 08:28:37 UTC  CROP  P37 P37_c01.jpg scan_box=1170,1495,1305,1596 size=700x524
2026-12-03 08:28:37 UTC  CROP  P39 P39_c01.jpg scan_box=455,1661,612,1721 size=700x268
2026-12-03 08:31:26 UTC  CROP  X01 X01_c01.jpg scan_box=1181,1511,1231,1579 size=515x700 on=G03
2026-12-03 08:31:26 UTC  CROP  X02 X02_c01.jpg scan_box=520,1663,561,1706 size=667x700 on=G03
2026-12-03 08:31:26 UTC  CROP  X03 X03_c01.jpg scan_box=397,1856,518,1926 size=700x405 on=G03
2026-12-03 08:34:42 UTC  APPLY-STOPPED  rows P29 and P64 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:35:27 UTC  APPLY  places=37 changed=18 page_sha256=3eba8047ae079b9497f0be44e4b5f6e6b47017ea5625dd9538fece7d03994e8d answers_sha256=57dd1d2fe251a0a76d0607672e8108a07fd332269adda0b5f65f2e069d4d9818 unknown_commands=0
2026-12-03 08:35:27 UTC  DONE  all conditions hold
```
