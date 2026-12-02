# How the run worked: Q161x3_09_161-3_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_09_161-3_051

Page: cote 161-3, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:04 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=30
2026-12-02 09:05:25 UTC  CROP  P01 P01_c01.jpg scan_box=761,18,940,78 size=700x235 on=G01
2026-12-02 09:05:25 UTC  CROP  P02 P02_c01.jpg scan_box=599,201,761,305 size=700x449 on=G01
2026-12-02 09:05:25 UTC  CROP  P03 P03_c01.jpg scan_box=179,243,536,464 size=700x433 on=G02
2026-12-02 09:05:25 UTC  CROP  P04 P04_c01.jpg scan_box=765,268,1013,437 size=700x477 on=G02
2026-12-02 09:05:25 UTC  CROP  P05 P05_c01.jpg scan_box=1101,274,1483,430 size=700x286 on=G02
2026-12-02 09:05:26 UTC  CROP  P06 P06_c01.jpg scan_box=739,567,940,646 size=700x275 on=G02
2026-12-02 09:05:26 UTC  CROP  P09 P09_c01.jpg scan_box=659,1114,1251,1218 size=700x123 on=G03
2026-12-02 09:05:26 UTC  CROP  P10 P10_c01.jpg scan_box=1408,1002,1601,1062 size=700x218 on=G03
2026-12-02 09:05:26 UTC  CROP  P11 P11_c01.jpg scan_box=1401,1061,1640,1109 size=700x141 on=G03
2026-12-02 09:05:26 UTC  CROP  P12 P12_c01.jpg scan_box=1316,1090,1709,1208 size=700x210 on=G03
2026-12-02 09:05:27 UTC  CROP  P12 P12_c02.jpg scan_box=1299,1187,1663,1288 size=700x194 on=G03
2026-12-02 09:05:27 UTC  CROP  P13 P13_c01.jpg scan_box=678,1383,879,1473 size=700x313 on=G04
2026-12-02 09:05:27 UTC  CROP  P14 P14_c01.jpg scan_box=37,1478,236,1598 size=700x422 on=G04
2026-12-02 09:05:27 UTC  CROP  P15 P15_c01.jpg scan_box=218,1469,389,1598 size=700x528 on=G04
2026-12-02 09:05:27 UTC  CROP  P16 P16_c01.jpg scan_box=494,1511,749,1575 size=700x176 on=G04
2026-12-02 09:05:28 UTC  CROP  P18 P18_c01.jpg scan_box=861,1410,1354,1529 size=700x169 on=G04
2026-12-02 09:05:28 UTC  CROP  P19 P19_c01.jpg scan_box=284,1603,546,1679 size=700x203 on=G04
2026-12-02 09:05:28 UTC  CROP  P20 P20_c01.jpg scan_box=420,1642,653,1750 size=700x324 on=G04
2026-12-02 09:05:28 UTC  CROP  P21 P21_c01.jpg scan_box=1161,1662,1333,1726 size=700x260 on=G04
2026-12-02 09:05:28 UTC  CROP  P22 P22_c01.jpg scan_box=1248,1660,1464,1733 size=700x237 on=G05
2026-12-02 09:05:29 UTC  CROP  P23 P23_c01.jpg scan_box=264,1766,654,1851 size=700x153 on=G04
2026-12-02 09:05:29 UTC  CROP  P24 P24_c01.jpg scan_box=974,1738,1179,1828 size=700x307 on=G05
2026-12-02 09:05:29 UTC  CROP  P25 P25_c01.jpg scan_box=1248,1693,1714,1804 size=700x167 on=G05
2026-12-02 09:05:29 UTC  CROP  P27 P27_c01.jpg scan_box=191,1939,520,2006 size=700x143 on=G05
2026-12-02 09:05:29 UTC  CROP  P29 P29_c01.jpg scan_box=685,1912,971,1987 size=700x184 on=G05
2026-12-02 09:06:44 UTC  CROP  P02 P02_c02.jpg scan_box=381,151,529,242 size=700x430 on=G01
2026-12-02 09:06:44 UTC  CROP  P09 P09_c02.jpg scan_box=231,1024,396,1219 size=592x700 on=G03
2026-12-02 09:06:45 UTC  CROP  P31 P31_c01.jpg scan_box=589,205,742,304 size=700x453 on=G02
2026-12-02 09:06:45 UTC  CROP  P32 P32_c01.jpg scan_box=1372,2110,1592,2202 size=700x293 on=G05
2026-12-02 09:06:45 UTC  CROP  P33 P33_c01.jpg scan_box=19,2045,220,2210 size=700x575 on=page.jpg
2026-12-02 09:07:37 UTC  READINGS  places=27 letters=53 seen_sha256=00782bd161ce70eb2bfa9fd1b75f299b73ea85fc82a9afd01131880fa70845db
2026-12-02 09:09:28 UTC  CROP  P13 P13_c02.jpg scan_box=362,1400,811,1505 size=700x164 on=G04
2026-12-02 09:09:29 UTC  CROP  P25 P25_c02.jpg scan_box=1255,1700,1494,1771 size=700x208 on=G05
2026-12-02 09:09:29 UTC  CROP  P31 P31_c02.jpg scan_box=1092,775,1709,879 size=700x118 on=G03
2026-12-02 09:13:02 UTC  APPLY  places=27 changed=9 page_sha256=10d32fdc60494b08e9f93fdaab3dd2235cc1554bc884942ea53f7f3c61cd9473 answers_sha256=b6a1ab75b885244463e8162f6ac49b21ba52e804d4ea70a75d6f7d532245280a unknown_commands=0
2026-12-02 09:13:02 UTC  DONE  all conditions hold
2026-12-02 09:40:03 UTC  DONE  all conditions hold
```
