# How the run worked: Q4_09_4_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q4_09_4_012

Page: cote 4, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 08:50:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 3 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: P11 (none (G03 x1.00)), P27 (none (G05 x1.00)), P30 (none (G06 x1.00)).

## The log

```
2026-12-02 08:20:08 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=35
2026-12-02 08:23:03 UTC  CROP  P02 P02_c01.jpg scan_box=1189,183,1266,228 size=700x409
2026-12-02 08:23:03 UTC  CROP  P03 P03_c01.jpg scan_box=1452,174,1585,234 size=700x316
2026-12-02 08:23:03 UTC  CROP  P04 P04_c01.jpg scan_box=303,257,557,314 size=700x157
2026-12-02 08:23:03 UTC  CROP  P05 P05_c01.jpg scan_box=731,256,929,313 size=700x202
2026-12-02 08:23:03 UTC  CROP  P07 P07_c01.jpg scan_box=257,434,431,482 size=700x193
2026-12-02 08:23:04 UTC  CROP  P12 P12_c01.jpg scan_box=835,856,983,894 size=700x180
2026-12-02 08:23:04 UTC  CROP  P12 P12_c02.jpg scan_box=1315,857,1666,905 size=700x96
2026-12-02 08:23:04 UTC  CROP  P13 P13_c01.jpg scan_box=230,937,312,1011 size=700x632
2026-12-02 08:23:04 UTC  CROP  P14 P14_c01.jpg scan_box=736,964,859,1014 size=700x285
2026-12-02 08:23:04 UTC  CROP  P16 P16_c01.jpg scan_box=396,1061,640,1112 size=700x146
2026-12-02 08:23:04 UTC  CROP  P16 P16_c02.jpg scan_box=738,1066,865,1111 size=700x248
2026-12-02 08:23:05 UTC  CROP  P16 P16_c03.jpg scan_box=869,1064,1350,1113 size=700x71
2026-12-02 08:23:05 UTC  CROP  P17 P17_c01.jpg scan_box=822,1113,955,1186 size=700x384
2026-12-02 08:23:05 UTC  CROP  P18 P18_c01.jpg scan_box=1572,1105,1668,1160 size=700x401
2026-12-02 08:23:05 UTC  CROP  P20 P20_c01.jpg scan_box=794,1282,1209,1334 size=700x88
2026-12-02 08:23:05 UTC  CROP  P21 P21_c01.jpg scan_box=1213,1318,1263,1366 size=700x672
2026-12-02 08:23:06 UTC  CROP  P24 P24_c01.jpg scan_box=367,1536,431,1583 size=700x514
2026-12-02 08:23:06 UTC  CROP  P25 P25_c01.jpg scan_box=607,1533,856,1582 size=700x138
2026-12-02 08:23:06 UTC  CROP  P31 P31_c01.jpg scan_box=724,1810,774,1878 size=515x700
2026-12-02 08:23:06 UTC  CROP  P32 P32_c01.jpg scan_box=952,1798,1103,1871 size=700x338
2026-12-02 08:23:06 UTC  CROP  P35 P35_c01.jpg scan_box=1291,1957,1666,2022 size=700x121
2026-12-02 08:23:06 UTC  CROP  P36 P36_c01.jpg scan_box=41,2076,96,2116 size=700x509 on=G07
2026-12-02 08:25:23 UTC  CROP  P08 P08_c01.jpg scan_box=1499,467,1681,520 size=700x204
2026-12-02 08:25:23 UTC  CROP  P16 P16_c04.jpg scan_box=439,1097,858,1128 size=700x52
2026-12-02 08:25:23 UTC  CROP  P22 P22_c01.jpg scan_box=1542,1391,1681,1439 size=700x242
2026-12-02 08:26:42 UTC  CROP  P07 P07_c02.jpg scan_box=1439,371,1681,436 size=700x188
2026-12-02 08:29:01 UTC  READINGS  places=25 letters=48 seen_sha256=32d00f180cce09c3396230d644ad99a5d4004eacc5ed6221336edf8012d534f1
2026-12-02 08:39:26 UTC  CROP  X01 X01_c01.jpg scan_box=874,884,1170,944 size=700x142 on=G03
2026-12-02 08:40:32 UTC  CROP  P02 P02_c02.jpg scan_box=1266,177,1442,234 size=700x227
2026-12-02 08:40:32 UTC  CROP  P13 P13_c02.jpg scan_box=1456,897,1681,940 size=700x134
2026-12-02 08:49:47 UTC  APPLY  places=25 changed=18 page_sha256=7407045b9096270bf14caf19012867018354d3081fd770f3a608620a7c1e0bd0 answers_sha256=6b54838b622a2823ece2827666e0ee7a8e70e9bab8dfb9cb4fab987cf427c210 unknown_commands=0
2026-12-02 08:49:47 UTC  DONE  all conditions hold
2026-12-02 08:50:53 UTC  DONE  all conditions hold
```
