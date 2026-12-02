# How the run worked: Q93_04_93_156

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_04_93_156

Page: cote 93, scan 156. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:16:09 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=22
2026-12-02 09:17:53 UTC  CROP  P03 P03_c01.jpg scan_box=725,150,904,243 size=700x364
2026-12-02 09:17:53 UTC  CROP  P04 P04_c01.jpg scan_box=1110,354,1328,435 size=700x260
2026-12-02 09:17:53 UTC  CROP  P05 P05_c01.jpg scan_box=949,523,1372,624 size=700x167
2026-12-02 09:17:53 UTC  CROP  P06 P06_c01.jpg scan_box=292,645,564,732 size=700x224
2026-12-02 09:17:53 UTC  CROP  P07 P07_c01.jpg scan_box=1110,699,1356,810 size=700x316
2026-12-02 09:17:53 UTC  CROP  P07 P07_c02.jpg scan_box=1459,702,1650,818 size=700x425
2026-12-02 09:17:54 UTC  CROP  P09 P09_c01.jpg scan_box=1021,919,1350,1036 size=700x249
2026-12-02 09:17:54 UTC  CROP  P10 P10_c01.jpg scan_box=296,1078,564,1158 size=700x209
2026-12-02 09:17:54 UTC  CROP  P11 P11_c01.jpg scan_box=1217,1113,1397,1218 size=700x408
2026-12-02 09:17:54 UTC  CROP  P11 P11_c02.jpg scan_box=1207,1210,1503,1300 size=700x213
2026-12-02 09:17:55 UTC  CROP  P12 P12_c01.jpg scan_box=733,1305,1102,1393 size=700x167
2026-12-02 09:17:55 UTC  CROP  P13 P13_c01.jpg scan_box=307,1420,601,1496 size=700x181
2026-12-02 09:17:55 UTC  CROP  P14 P14_c01.jpg scan_box=1351,1321,1663,1442 size=700x271
2026-12-02 09:17:55 UTC  CROP  P15 P15_c01.jpg scan_box=572,1507,664,1576 size=700x525
2026-12-02 09:17:55 UTC  CROP  P15 P15_c02.jpg scan_box=866,1466,1171,1557 size=700x209
2026-12-02 09:17:55 UTC  CROP  P16 P16_c01.jpg scan_box=312,1572,1017,1651 size=700x78
2026-12-02 09:17:56 UTC  CROP  P17 P17_c01.jpg scan_box=716,1593,1012,1686 size=700x220
2026-12-02 09:17:56 UTC  CROP  P18 P18_c01.jpg scan_box=647,1701,813,1803 size=700x430
2026-12-02 09:17:56 UTC  CROP  P18 P18_c02.jpg scan_box=1082,1686,1262,1784 size=700x381
2026-12-02 09:17:56 UTC  CROP  P18 P18_c03.jpg scan_box=1472,1652,1664,1756 size=700x379
2026-12-02 09:17:56 UTC  CROP  P19 P19_c01.jpg scan_box=318,1840,607,1946 size=700x257
2026-12-02 09:17:56 UTC  CROP  P20 P20_c01.jpg scan_box=670,1842,731,1909 size=637x700
2026-12-02 09:17:56 UTC  CROP  P21 P21_c01.jpg scan_box=929,1811,1022,1876 size=700x489
2026-12-02 09:17:57 UTC  CROP  P22 P22_c01.jpg scan_box=1018,1887,1276,2002 size=700x312
2026-12-02 09:17:57 UTC  CROP  P22 P22_c02.jpg scan_box=1468,1865,1669,2004 size=700x484
2026-12-02 09:19:30 UTC  READINGS  places=19 letters=38 seen_sha256=3728206f74c7c5f3f980664d286c28e9a86da5fa4fd52bd8df6f26ba380d888b
2026-12-02 09:21:19 UTC  CROP  P16 P16_c02.jpg scan_box=412,1596,561,1653 size=700x268
2026-12-02 09:21:19 UTC  CROP  P22 P22_c03.jpg scan_box=1084,1894,1227,1988 size=700x460
2026-12-02 09:21:19 UTC  CROP  P18 P18_c04.jpg scan_box=1263,1652,1438,1763 size=700x444
2026-12-02 09:24:09 UTC  APPLY  places=19 changed=8 page_sha256=494a6502b3bcbbda95401f9752267338ea3862121d26c2f3b14a4984e3e68fc3 answers_sha256=4cff82f031f96f087af150db8ece063253ce5cfdf7ae6d6422b83d2aa5ee0b9d unknown_commands=0
2026-12-02 09:24:09 UTC  DONE  all conditions hold
2026-12-02 09:43:20 UTC  APPLY  places=19 changed=8 page_sha256=494a6502b3bcbbda95401f9752267338ea3862121d26c2f3b14a4984e3e68fc3 answers_sha256=c2bb56d1591caab62e59de79e924d38a08286edcbfe56459797a4ebbf78e6039 unknown_commands=0
2026-12-02 09:43:20 UTC  DONE  all conditions hold
2026-12-02 09:47:18 UTC  DONE  all conditions hold
```
