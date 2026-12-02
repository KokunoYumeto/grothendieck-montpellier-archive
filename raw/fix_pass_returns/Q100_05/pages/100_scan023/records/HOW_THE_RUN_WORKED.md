# How the run worked: Q100_05_100_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_05_100_023

Page: cote 100, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 19:38:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:28:46 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=36
2026-12-02 19:29:52 UTC  CROP  P03 P03_c01.jpg scan_box=470,108,576,206 size=700x647
2026-12-02 19:29:52 UTC  CROP  P04 P04_c01.jpg scan_box=854,124,969,195 size=700x432
2026-12-02 19:29:53 UTC  CROP  P06 P06_c01.jpg scan_box=1065,285,1353,353 size=700x165
2026-12-02 19:29:53 UTC  CROP  P08 P08_c01.jpg scan_box=376,459,496,540 size=700x472
2026-12-02 19:29:54 UTC  CROP  P09 P09_c01.jpg scan_box=1193,522,1315,577 size=700x316
2026-12-02 19:29:55 UTC  CROP  P13 P13_c01.jpg scan_box=832,890,1114,973 size=700x206
2026-12-02 19:29:56 UTC  CROP  P15 P15_c01.jpg scan_box=1079,955,1554,1037 size=700x121
2026-12-02 19:29:57 UTC  CROP  P18 P18_c01.jpg scan_box=727,1143,929,1217 size=700x256
2026-12-02 19:29:57 UTC  CROP  P20 P20_c01.jpg scan_box=326,1217,646,1486 size=700x588
2026-12-02 19:29:58 UTC  CROP  P21 P21_c01.jpg scan_box=957,1278,1179,1360 size=700x259
2026-12-02 19:29:58 UTC  CROP  P23 P23_c01.jpg scan_box=1150,1397,1457,1491 size=700x214
2026-12-02 19:29:59 UTC  CROP  P26 P26_c01.jpg scan_box=810,1653,1018,1717 size=700x215
2026-12-02 19:29:59 UTC  CROP  P28 P28_c01.jpg scan_box=1398,1572,1644,1692 size=700x341
2026-12-02 19:30:00 UTC  CROP  P29 P29_c01.jpg scan_box=1275,1675,1712,1770 size=700x152
2026-12-02 19:30:01 UTC  CROP  P31 P31_c01.jpg scan_box=706,1934,833,1997 size=700x347
2026-12-02 19:30:01 UTC  CROP  P32 P32_c01.jpg scan_box=1551,1886,1717,1959 size=700x308
2026-12-02 19:30:02 UTC  CROP  P33 P33_c01.jpg scan_box=349,2022,456,2094 size=700x471
2026-12-02 19:30:02 UTC  CROP  P34 P34_c01.jpg scan_box=851,1954,1211,2048 size=700x183
2026-12-02 19:30:03 UTC  CROP  P35 P35_c01.jpg scan_box=1239,1961,1705,2060 size=700x149
2026-12-02 19:30:04 UTC  CROP  P36 P36_c01.jpg scan_box=846,2064,898,2115 size=700x687
2026-12-02 19:30:05 UTC  CROP  P37 P37_c01.jpg scan_box=21,137,190,341 size=580x700 on=G01
2026-12-02 19:31:13 UTC  CROP  P36 P36_c02.jpg scan_box=563,2074,850,2158 size=700x205
2026-12-02 19:31:13 UTC  CROP  P27 P27_c01.jpg scan_box=1158,1606,1353,1693 size=700x312 on=G05
2026-12-02 19:32:06 UTC  READINGS  places=21 letters=42 seen_sha256=c3e03c98ae03ba45c41044a59a44b41aab6cfbb7abe3e8d0bee274dc1546e1ac
2026-12-02 19:33:44 UTC  CROP  X01 X01_c01.jpg scan_box=1092,969,1207,1026 size=700x347 on=G03
2026-12-02 19:33:44 UTC  CROP  P34 P34_c02.jpg scan_box=1279,1923,1525,1984 size=700x174
2026-12-02 19:33:45 UTC  CROP  P35 P35_c02.jpg scan_box=767,2024,1040,2087 size=700x162
2026-12-02 19:34:30 UTC  CROP  X02 X02_c01.jpg scan_box=971,1215,1058,1274 size=700x475 on=G04
2026-12-02 19:36:00 UTC  APPLY  places=21 changed=13 page_sha256=fd4a31649fa8f834464e5d3bf39d04bfd71650b6f34e0ab84efab0209461f17a answers_sha256=82a70174584dbcc3a30a32e6408c9069e3695f52cd42b4ef263e609a8b0fb82c unknown_commands=1
2026-12-02 19:36:01 UTC  DONE  all conditions hold
2026-12-02 19:38:01 UTC  DONE  all conditions hold
```
