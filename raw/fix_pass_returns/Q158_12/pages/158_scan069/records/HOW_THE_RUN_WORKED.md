# How the run worked: Q158_12_158_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_12_158_069

Page: cote 158, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 10 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 11 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 22 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: P31 (none (G05 x0.81)).

## The log

```
2026-12-02 08:59:09 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=32
2026-12-02 09:01:23 UTC  CROP  P01 P01_c01.jpg scan_box=276,18,539,107 size=700x237
2026-12-02 09:01:23 UTC  CROP  P01 P01_c02.jpg scan_box=344,282,473,379 size=700x526
2026-12-02 09:01:23 UTC  CROP  P02 P02_c01.jpg scan_box=886,118,1037,221 size=700x477
2026-12-02 09:01:23 UTC  CROP  P03 P03_c01.jpg scan_box=812,402,933,520 size=700x683
2026-12-02 09:01:23 UTC  CROP  P04 P04_c01.jpg scan_box=187,495,364,750 size=486x700 on=G01
2026-12-02 09:01:24 UTC  CROP  P05 P05_c01.jpg scan_box=502,597,581,666 size=700x611 on=G01
2026-12-02 09:01:24 UTC  CROP  P06 P06_c01.jpg scan_box=641,526,762,614 size=700x509
2026-12-02 09:01:24 UTC  CROP  P08 P08_c01.jpg scan_box=466,834,733,919 size=700x223 on=G02
2026-12-02 09:01:24 UTC  CROP  P09 P09_c01.jpg scan_box=103,966,749,1085 size=700x129 on=G02
2026-12-02 09:01:24 UTC  CROP  P10 P10_c01.jpg scan_box=117,1057,361,1172 size=700x330
2026-12-02 09:01:24 UTC  CROP  P11 P11_c01.jpg scan_box=890,901,1300,976 size=700x128
2026-12-02 09:01:25 UTC  CROP  P12 P12_c01.jpg scan_box=1482,883,1665,992 size=700x417
2026-12-02 09:01:25 UTC  CROP  P13 P13_c01.jpg scan_box=1102,1038,1363,1134 size=700x257
2026-12-02 09:01:25 UTC  CROP  P13 P13_c02.jpg scan_box=1094,1184,1547,1255 size=700x110
2026-12-02 09:01:25 UTC  CROP  P14 P14_c01.jpg scan_box=898,1264,1037,1357 size=700x468
2026-12-02 09:01:25 UTC  CROP  P16 P16_c01.jpg scan_box=1004,1314,1281,1418 size=700x263
2026-12-02 09:01:25 UTC  CROP  P18 P18_c01.jpg scan_box=888,1461,1242,1529 size=700x134
2026-12-02 09:01:26 UTC  CROP  P19 P19_c01.jpg scan_box=1260,1461,1325,1512 size=700x549
2026-12-02 09:01:26 UTC  CROP  P20 P20_c01.jpg scan_box=898,1505,1236,1567 size=700x128
2026-12-02 09:02:09 UTC  CROP  P21 P21_c01.jpg scan_box=1336,2266,1564,2348 size=700x252 on=G06
2026-12-02 09:02:09 UTC  CROP  P22 P22_c01.jpg scan_box=1014,2274,1264,2346 size=700x202 on=G06
2026-12-02 09:02:09 UTC  CROP  P23 P23_c01.jpg scan_box=1302,2234,1556,2296 size=700x171 on=G06
2026-12-02 09:02:09 UTC  CROP  P24 P24_c01.jpg scan_box=1392,1997,1546,2059 size=700x282
2026-12-02 09:02:09 UTC  CROP  P25 P25_c01.jpg scan_box=1406,1904,1548,2007 size=700x508
2026-12-02 09:02:09 UTC  CROP  P27 P27_c01.jpg scan_box=323,2036,454,2101 size=700x347
2026-12-02 09:02:09 UTC  CROP  P28 P28_c01.jpg scan_box=793,1953,1017,2012 size=700x184
2026-12-02 09:02:10 UTC  CROP  P29 P29_c01.jpg scan_box=753,1799,1319,1867 size=700x84
2026-12-02 09:02:10 UTC  CROP  P32 P32_c01.jpg scan_box=126,1716,321,1804 size=700x316
2026-12-02 09:02:10 UTC  CROP  P33 P33_c01.jpg scan_box=344,1615,516,1742 size=700x517
2026-12-02 09:02:10 UTC  CROP  P34 P34_c01.jpg scan_box=958,1618,1304,1733 size=700x233 on=G05
2026-12-02 09:02:10 UTC  CROP  P34 P34_c02.jpg scan_box=1304,1595,1661,1737 size=700x278 on=G05
2026-12-02 09:03:23 UTC  READINGS  places=31 letters=62 seen_sha256=e9e34852ac9942e52e56c5b043c2f7fe8bd9e163bf287ed5c7e92fcdc6dff846
2026-12-02 09:05:00 UTC  CROP  P01 P01_c03.jpg scan_box=88,234,353,459 size=700x594
2026-12-02 09:05:01 UTC  CROP  P12 P12_c02.jpg scan_box=1288,900,1494,976 size=700x258
2026-12-02 09:07:22 UTC  APPLY  places=31 changed=12 page_sha256=4d3b679c55fe62457e6f2aa564343b2f6a8be62c66c49a7895dee93364b1dfea answers_sha256=e3de955aadea506f13ffa90248cce1860162a3d3afec86d3699dd10c99288903 unknown_commands=0
2026-12-02 09:07:22 UTC  DONE  all conditions hold
2026-12-02 09:35:46 UTC  DONE  all conditions hold
```
