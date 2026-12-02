# How the run worked: Q60_02_60_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_02_60_047

Page: cote 60, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:10:10 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=23
2026-12-02 12:11:12 UTC  CROP  P02 P02_c01.jpg scan_box=1184,464,1482,551 size=700x204
2026-12-02 12:11:13 UTC  CROP  P04 P04_c01.jpg scan_box=1370,576,1521,655 size=700x366
2026-12-02 12:11:13 UTC  CROP  P05 P05_c01.jpg scan_box=1241,639,1623,728 size=700x163
2026-12-02 12:11:13 UTC  CROP  P06 P06_c01.jpg scan_box=570,753,671,865 size=631x700
2026-12-02 12:11:13 UTC  CROP  P08 P08_c01.jpg scan_box=510,888,950,1003 size=700x183
2026-12-02 12:11:14 UTC  CROP  P08 P08_c02.jpg scan_box=1544,876,1643,953 size=700x544
2026-12-02 12:11:14 UTC  CROP  P09 P09_c01.jpg scan_box=270,1026,604,1106 size=700x168
2026-12-02 12:11:14 UTC  CROP  P10 P10_c01.jpg scan_box=283,1091,833,1173 size=700x104
2026-12-02 12:11:14 UTC  CROP  P14 P14_c01.jpg scan_box=527,1316,732,1434 size=700x403
2026-12-02 12:11:15 UTC  CROP  P14 P14_c02.jpg scan_box=769,1315,983,1430 size=700x376
2026-12-02 12:11:15 UTC  CROP  P14 P14_c03.jpg scan_box=1064,1313,1472,1450 size=700x235
2026-12-02 12:11:15 UTC  CROP  P15 P15_c01.jpg scan_box=329,1577,399,1673 size=510x700
2026-12-02 12:11:15 UTC  CROP  P16 P16_c01.jpg scan_box=423,1585,545,1642 size=700x327
2026-12-02 12:11:15 UTC  CROP  P17 P17_c01.jpg scan_box=573,1590,651,1645 size=700x494
2026-12-02 12:11:16 UTC  CROP  P19 P19_c01.jpg scan_box=1228,1549,1424,1616 size=700x239
2026-12-02 12:11:16 UTC  CROP  P20 P20_c01.jpg scan_box=1452,1555,1624,1630 size=700x305
2026-12-02 12:11:16 UTC  CROP  P21 P21_c01.jpg scan_box=556,1611,817,1733 size=700x327
2026-12-02 12:11:16 UTC  CROP  P22 P22_c01.jpg scan_box=903,1608,1176,1723 size=700x295
2026-12-02 12:12:39 UTC  CROP  P19 P19_c02.jpg scan_box=1130,1548,1440,1639 size=700x205
2026-12-02 12:12:40 UTC  CROP  P10 P10_c02.jpg scan_box=608,1083,824,1154 size=700x230
2026-12-02 12:12:40 UTC  CROP  P07 P07_c01.jpg scan_box=935,760,1084,853 size=700x437
2026-12-02 12:12:40 UTC  CROP  P11 P11_c01.jpg scan_box=863,1064,1263,1143 size=700x138
2026-12-02 12:13:33 UTC  READINGS  places=19 letters=32 seen_sha256=17326c877ef44044c59e59a8de6e569493df065c675f93eaa4a7d2acfe538e42
2026-12-02 12:13:50 UTC  CROP  X01 X01_c01.jpg scan_box=600,1665,861,1732 size=700x180 on=G04
2026-12-02 12:15:50 UTC  APPLY  places=19 changed=11 page_sha256=3545a8c88a9c21a670966f7c18607398016df811bf05117804855d38779876e4 answers_sha256=90ae8cfa63dbd5f614469edb309f17708ea7af0403fbd242e177dfc3eb4e1b86 unknown_commands=0
2026-12-02 12:15:50 UTC  DONE  all conditions hold
2026-12-02 12:17:36 UTC  DONE  all conditions hold
```
