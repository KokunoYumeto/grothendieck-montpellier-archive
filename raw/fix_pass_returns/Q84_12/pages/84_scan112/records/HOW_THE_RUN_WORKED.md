# How the run worked: Q84_12_84_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_12_84_112

Page: cote 84, scan 112. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:24 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=19
2026-12-02 11:56:42 UTC  CROP  P01 P01_c01.jpg scan_box=1168,54,1385,114 size=700x194
2026-12-02 11:56:42 UTC  CROP  P03 P03_c01.jpg scan_box=1094,404,1381,496 size=700x224
2026-12-02 11:56:42 UTC  CROP  P04 P04_c01.jpg scan_box=204,494,848,624 size=700x141 on=G02
2026-12-02 11:56:42 UTC  CROP  P06 P06_c01.jpg scan_box=1233,569,1644,653 size=700x143
2026-12-02 11:56:42 UTC  CROP  P07 P07_c01.jpg scan_box=245,696,440,778 size=700x294
2026-12-02 11:56:42 UTC  CROP  P08 P08_c01.jpg scan_box=1059,646,1290,716 size=700x212
2026-12-02 11:56:43 UTC  CROP  P09 P09_c01.jpg scan_box=505,775,921,874 size=700x167
2026-12-02 11:56:43 UTC  CROP  P10 P10_c01.jpg scan_box=450,1131,615,1217 size=700x365 on=G03
2026-12-02 11:56:43 UTC  CROP  P11 P11_c01.jpg scan_box=524,1361,721,1452 size=700x323
2026-12-02 11:56:43 UTC  CROP  P11 P11_c02.jpg scan_box=959,1321,1073,1423 size=700x626
2026-12-02 11:56:43 UTC  CROP  P12 P12_c01.jpg scan_box=609,1773,858,1854 size=700x228 on=G04
2026-12-02 11:56:43 UTC  CROP  P12 P12_c02.jpg scan_box=917,1749,1085,1829 size=700x333 on=G04
2026-12-02 11:56:44 UTC  CROP  P14 P14_c01.jpg scan_box=498,1869,791,1950 size=700x194 on=G04
2026-12-02 11:56:44 UTC  CROP  P17 P17_c01.jpg scan_box=1048,1927,1250,2002 size=700x260
2026-12-02 11:56:44 UTC  CROP  P19 P19_c01.jpg scan_box=658,2152,1132,2248 size=700x142
2026-12-02 11:56:44 UTC  CROP  P19 P19_c02.jpg scan_box=1211,2134,1568,2241 size=700x210
2026-12-02 11:56:44 UTC  CROP  P20 P20_c01.jpg scan_box=0,507,676,1002 size=700x513 on=G02
2026-12-02 11:56:44 UTC  CROP  P21 P21_c01.jpg scan_box=1323,745,1649,1079 size=683x700 on=G02
2026-12-02 11:56:45 UTC  CROP  P22 P22_c01.jpg scan_box=1245,1179,1653,1411 size=700x398 on=G03
2026-12-02 11:56:45 UTC  CROP  P22 P22_c02.jpg scan_box=1258,1373,1642,1620 size=700x450 on=G03
2026-12-02 11:58:24 UTC  CROP  X01 X01_c01.jpg scan_box=547,125,840,374 size=700x595 on=G01
2026-12-02 11:58:24 UTC  CROP  P09 P09_c02.jpg scan_box=994,772,1299,862 size=700x207
2026-12-02 11:58:24 UTC  CROP  P20 P20_c02.jpg scan_box=0,629,486,995 size=700x527 on=G02
2026-12-02 11:59:34 UTC  READINGS  places=16 letters=31 seen_sha256=18fcf1c4bd12799bf3bf0f26eec4a9cca6e8c46fcb09543769edfac95876fe05
2026-12-02 12:03:39 UTC  APPLY  places=16 changed=11 page_sha256=798fe07eae02ae69d03df4e2369bc9457c465e2815dc9d5b514ea8b0cb1e51d8 answers_sha256=78e90ff320112b7c447abbefb42cee72dc13bed25f9d822705a266daa7774fd3 unknown_commands=0
2026-12-02 12:03:39 UTC  DONE  all conditions hold
2026-12-02 12:18:44 UTC  DONE  all conditions hold
```
