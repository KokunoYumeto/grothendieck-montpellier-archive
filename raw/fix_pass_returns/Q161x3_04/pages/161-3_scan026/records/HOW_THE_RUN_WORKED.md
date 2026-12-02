# How the run worked: Q161x3_04_161-3_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_04_161-3_026

Page: cote 161-3, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 09:18:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:06:48 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=30
2026-12-02 09:07:42 UTC  CROP  P01 P01_c01.jpg scan_box=1364,57,1557,115 size=700x210
2026-12-02 09:07:42 UTC  CROP  P03 P03_c01.jpg scan_box=298,188,397,242 size=700x382
2026-12-02 09:07:43 UTC  CROP  P04 P04_c01.jpg scan_box=483,243,702,301 size=700x185
2026-12-02 09:07:43 UTC  CROP  P05 P05_c01.jpg scan_box=457,427,812,519 size=700x181
2026-12-02 09:07:43 UTC  CROP  P05 P05_c02.jpg scan_box=931,436,1334,501 size=700x113
2026-12-02 09:07:43 UTC  CROP  P05 P05_c03.jpg scan_box=546,515,972,584 size=700x113
2026-12-02 09:07:43 UTC  CROP  P07 P07_c01.jpg scan_box=1468,594,1651,667 size=700x279
2026-12-02 09:07:43 UTC  CROP  P07 P07_c02.jpg scan_box=348,709,692,797 size=700x179
2026-12-02 09:07:44 UTC  CROP  P08 P08_c01.jpg scan_box=748,709,1010,791 size=700x219
2026-12-02 09:07:44 UTC  CROP  P08 P08_c02.jpg scan_box=1016,687,1438,763 size=700x126
2026-12-02 09:07:44 UTC  CROP  P09 P09_c01.jpg scan_box=911,773,1167,855 size=700x224
2026-12-02 09:07:44 UTC  CROP  P11 P11_c01.jpg scan_box=769,929,1047,1003 size=700x186
2026-12-02 09:07:44 UTC  CROP  P12 P12_c01.jpg scan_box=340,1030,592,1109 size=700x219
2026-12-02 09:07:44 UTC  CROP  P13 P13_c01.jpg scan_box=861,1027,943,1099 size=700x615
2026-12-02 09:07:45 UTC  CROP  P14 P14_c01.jpg scan_box=942,1025,1130,1089 size=700x238
2026-12-02 09:08:34 UTC  CROP  P16 P16_c01.jpg scan_box=353,1201,486,1272 size=700x374
2026-12-02 09:08:34 UTC  CROP  P17 P17_c01.jpg scan_box=948,1276,1012,1338 size=700x678
2026-12-02 09:08:34 UTC  CROP  P18 P18_c01.jpg scan_box=1266,1259,1532,1312 size=700x139
2026-12-02 09:08:34 UTC  CROP  P19 P19_c01.jpg scan_box=553,1401,749,1486 size=700x304
2026-12-02 09:08:35 UTC  CROP  P19 P19_c02.jpg scan_box=748,1403,1040,1481 size=700x187
2026-12-02 09:08:35 UTC  CROP  P21 P21_c01.jpg scan_box=1051,1441,1329,1544 size=700x259
2026-12-02 09:08:35 UTC  CROP  P22 P22_c01.jpg scan_box=355,1664,473,1741 size=700x457
2026-12-02 09:08:35 UTC  CROP  P23 P23_c01.jpg scan_box=1189,1703,1317,1769 size=700x361
2026-12-02 09:08:35 UTC  CROP  P24 P24_c01.jpg scan_box=476,1770,677,1854 size=700x293
2026-12-02 09:08:35 UTC  CROP  P26 P26_c01.jpg scan_box=1377,1841,1561,1919 size=700x297
2026-12-02 09:08:36 UTC  CROP  P29 P29_c01.jpg scan_box=434,2100,885,2191 size=700x141
2026-12-02 09:08:36 UTC  CROP  P30 P30_c01.jpg scan_box=997,2078,1185,2159 size=700x302
2026-12-02 09:09:51 UTC  READINGS  places=22 letters=44 seen_sha256=411fc4192a73ebf259147060219ac509301d5d37f4c7ceb6b0dab9648214e351
2026-12-02 09:11:16 UTC  CROP  X01 X01_c01.jpg scan_box=1003,1171,1170,1243 size=700x302 on=G03
2026-12-02 09:14:18 UTC  APPLY  places=22 changed=10 page_sha256=695c863e29e7983fa2c7e14279b6c6fd709d81de88230f29adcc54657e65f950 answers_sha256=8b89f312330f38c43ffb85c918f33e8a09cd7d43baecf87a1bccae912236b81f unknown_commands=0
2026-12-02 09:14:18 UTC  DONE  all conditions hold
2026-12-02 09:18:13 UTC  DONE  all conditions hold
```
