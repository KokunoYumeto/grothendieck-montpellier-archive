# How the run worked: Q33_06_33_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_06_33_090

Page: cote 33, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 10:06:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:39:52 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=18
2026-12-02 09:41:34 UTC  CROP  P01 P01_c01.jpg scan_box=365,49,469,128 size=700x532
2026-12-02 09:41:34 UTC  CROP  P02 P02_c01.jpg scan_box=326,125,580,230 size=700x289
2026-12-02 09:41:34 UTC  CROP  P03 P03_c01.jpg scan_box=417,227,776,341 size=700x222
2026-12-02 09:41:34 UTC  CROP  P03 P03_c02.jpg scan_box=781,217,1208,327 size=700x180
2026-12-02 09:41:34 UTC  CROP  P03 P03_c03.jpg scan_box=1196,221,1578,329 size=700x198
2026-12-02 09:41:34 UTC  CROP  P03 P03_c04.jpg scan_box=938,334,1504,438 size=700x129
2026-12-02 09:41:35 UTC  CROP  P03 P03_c05.jpg scan_box=1027,441,1338,559 size=700x266
2026-12-02 09:41:35 UTC  CROP  P04 P04_c01.jpg scan_box=220,631,328,728 size=700x629
2026-12-02 09:41:35 UTC  CROP  P05 P05_c01.jpg scan_box=554,757,942,898 size=700x254
2026-12-02 09:41:35 UTC  CROP  P05 P05_c02.jpg scan_box=1011,741,1655,872 size=700x142
2026-12-02 09:41:35 UTC  CROP  P06 P06_c01.jpg scan_box=554,987,941,1120 size=700x241
2026-12-02 09:41:35 UTC  CROP  P06 P06_c02.jpg scan_box=1361,962,1658,1103 size=700x332
2026-12-02 09:41:35 UTC  CROP  P07 P07_c01.jpg scan_box=362,1179,660,1312 size=700x312
2026-12-02 09:41:36 UTC  CROP  P07 P07_c02.jpg scan_box=724,1159,1057,1311 size=700x320
2026-12-02 09:41:36 UTC  CROP  P08 P08_c01.jpg scan_box=570,1315,739,1420 size=700x435
2026-12-02 09:41:36 UTC  CROP  P09 P09_c01.jpg scan_box=1384,1276,1461,1345 size=700x627 on=G03
2026-12-02 09:41:36 UTC  CROP  P10 P10_c01.jpg scan_box=1521,1257,1598,1332 size=700x682 on=G03
2026-12-02 09:41:36 UTC  CROP  P11 P11_c01.jpg scan_box=769,1498,1155,1648 size=700x272
2026-12-02 09:41:36 UTC  CROP  P12 P12_c01.jpg scan_box=832,1644,1012,1761 size=700x455
2026-12-02 09:41:37 UTC  CROP  P12 P12_c02.jpg scan_box=1151,1606,1580,1745 size=700x227
2026-12-02 09:41:37 UTC  CROP  P13 P13_c01.jpg scan_box=548,1955,793,2029 size=700x211
2026-12-02 09:41:37 UTC  CROP  P15 P15_c01.jpg scan_box=1086,1919,1382,2004 size=700x201
2026-12-02 09:41:37 UTC  CROP  P19 P19_c01.jpg scan_box=53,876,301,1577 size=248x700 on=G02
2026-12-02 09:41:37 UTC  CROP  P20 P20_c01.jpg scan_box=1139,1164,1655,1240 size=700x103 on=G02
2026-12-02 09:41:37 UTC  CROP  P21 P21_c01.jpg scan_box=1101,1234,1658,1328 size=700x118 on=G02
2026-12-02 09:43:10 UTC  CROP  X01 X01_c01.jpg scan_box=1185,1934,1282,1989 size=700x397 on=G04
2026-12-02 09:43:56 UTC  READINGS  places=19 letters=38 seen_sha256=aaac4de9192128afae91bd90814fd2c34873b4bf0b53e0594882822d009c75f3
2026-12-02 09:47:14 UTC  APPLY  places=19 changed=9 page_sha256=82d13eb5e9e71df9fd1161b6cb0a939ccd4c733e4331a9cc37908cd64eac0300 answers_sha256=6f5ce097d1f538d14771b17758d2595518dc6e2a584f22c04aa4c07eca8209c6 unknown_commands=0
2026-12-02 09:47:14 UTC  DONE  all conditions hold
2026-12-02 10:06:40 UTC  DONE  all conditions hold
```
