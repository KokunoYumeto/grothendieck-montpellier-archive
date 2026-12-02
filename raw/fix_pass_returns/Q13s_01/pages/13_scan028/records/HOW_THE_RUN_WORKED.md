# How the run worked: Q13s_01_13_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q13s_01_13_028

Page: cote 13, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:27 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=25
2026-12-02 15:57:47 UTC  CROP  P01 P01_c01.jpg scan_box=796,175,1058,269 size=700x251
2026-12-02 15:57:47 UTC  CROP  P03 P03_c01.jpg scan_box=588,381,1063,493 size=700x165
2026-12-02 15:57:47 UTC  CROP  P03 P03_c02.jpg scan_box=1100,413,1521,542 size=700x214
2026-12-02 15:57:48 UTC  CROP  P06 P06_c01.jpg scan_box=745,951,1071,1038 size=700x187
2026-12-02 15:57:48 UTC  CROP  P07 P07_c01.jpg scan_box=1085,1074,1515,1146 size=700x117
2026-12-02 15:57:49 UTC  CROP  P13 P13_c01.jpg scan_box=820,1544,1068,1641 size=700x274
2026-12-02 15:57:49 UTC  CROP  P16 P16_c01.jpg scan_box=1333,1563,1523,1629 size=700x243
2026-12-02 15:57:50 UTC  CROP  P18 P18_c01.jpg scan_box=1038,1608,1418,1723 size=700x212
2026-12-02 15:57:50 UTC  CROP  P18 P18_c02.jpg scan_box=1061,1722,1525,1806 size=700x127
2026-12-02 15:57:51 UTC  CROP  P21 P21_c01.jpg scan_box=917,1839,1476,1920 size=700x101
2026-12-02 15:57:51 UTC  CROP  P22 P22_c01.jpg scan_box=760,1991,990,2057 size=700x201
2026-12-02 15:57:51 UTC  CROP  P22 P22_c02.jpg scan_box=1008,1955,1326,2042 size=700x192
2026-12-02 15:57:52 UTC  CROP  P23 P23_c01.jpg scan_box=231,2062,465,2139 size=700x230
2026-12-02 15:57:52 UTC  CROP  P24 P24_c01.jpg scan_box=795,2064,886,2118 size=700x415
2026-12-02 15:57:53 UTC  CROP  P25 P25_c01.jpg scan_box=1244,2057,1373,2118 size=700x331
2026-12-02 15:57:53 UTC  CROP  P04 P04_c01.jpg scan_box=924,762,1050,843 size=700x450 on=G02
2026-12-02 15:57:53 UTC  CROP  P08 P08_c01.jpg scan_box=1203,1316,1491,1403 size=700x211 on=G03
2026-12-02 15:57:54 UTC  CROP  P10 P10_c01.jpg scan_box=1250,1404,1477,1476 size=700x222 on=G04
2026-12-02 15:59:20 UTC  CROP  P07 P07_c02.jpg scan_box=1366,1074,1486,1133 size=700x344
2026-12-02 16:00:03 UTC  READINGS  places=12 letters=14 seen_sha256=5fd4dea1f94bb29e1640ad5761d76084b04ce12243793752aa90d01cf6872932
2026-12-02 16:02:27 UTC  CROP  X01 X01_c01.jpg scan_box=1216,1315,1479,1399 size=700x224 on=G03
2026-12-02 16:02:27 UTC  CROP  X02 X02_c01.jpg scan_box=1260,1410,1474,1470 size=700x196 on=G04
2026-12-02 16:03:59 UTC  APPLY  places=12 changed=9 page_sha256=fffeb4285db8b4c79d02de2b44e1af3692d11a3f87b2c21b8dd0abd7298f33a3 answers_sha256=42edc080db558d27cc3360865ae97a5ff7575593dff82104a572ed129beba53e unknown_commands=0
2026-12-02 16:03:59 UTC  DONE  all conditions hold
```
