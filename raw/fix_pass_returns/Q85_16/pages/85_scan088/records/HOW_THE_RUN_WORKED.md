# How the run worked: Q85_16_85_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_16_85_088

Page: cote 85, scan 88. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:01 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=20
2026-12-02 11:45:52 UTC  CROP  P04 P04_c01.jpg scan_box=1358,177,1669,333 size=700x351
2026-12-02 11:45:52 UTC  CROP  P05 P05_c01.jpg scan_box=1579,263,1648,332 size=700x700
2026-12-02 11:45:52 UTC  CROP  P06 P06_c01.jpg scan_box=1087,329,1215,407 size=700x427
2026-12-02 11:45:52 UTC  CROP  P07 P07_c01.jpg scan_box=1192,456,1379,528 size=700x270
2026-12-02 11:45:53 UTC  CROP  P08 P08_c01.jpg scan_box=583,522,1037,671 size=700x230
2026-12-02 11:45:53 UTC  CROP  P08 P08_c02.jpg scan_box=1113,529,1592,669 size=700x205
2026-12-02 11:45:53 UTC  CROP  P09 P09_c01.jpg scan_box=563,898,1299,1038 size=700x133
2026-12-02 11:45:53 UTC  CROP  P09 P09_c02.jpg scan_box=835,1179,1090,1237 size=700x159
2026-12-02 11:45:53 UTC  CROP  P10 P10_c01.jpg scan_box=738,1325,944,1388 size=700x214
2026-12-02 11:45:54 UTC  CROP  P11 P11_c01.jpg scan_box=287,1383,535,1716 size=521x700
2026-12-02 11:45:54 UTC  CROP  P11 P11_c02.jpg scan_box=572,1418,1266,1523 size=700x106
2026-12-02 11:45:54 UTC  CROP  P11 P11_c03.jpg scan_box=632,1518,1253,1706 size=700x212
2026-12-02 11:45:54 UTC  CROP  P14 P14_c01.jpg scan_box=674,1822,932,1906 size=700x228
2026-12-02 11:45:54 UTC  CROP  P15 P15_c01.jpg scan_box=1449,1794,1628,1893 size=700x387
2026-12-02 11:45:55 UTC  CROP  P16 P16_c01.jpg scan_box=637,1933,1291,2031 size=700x105
2026-12-02 11:45:55 UTC  CROP  P17 P17_c01.jpg scan_box=585,2070,1007,2160 size=700x149
2026-12-02 11:45:55 UTC  CROP  P18 P18_c01.jpg scan_box=1006,2049,1292,2133 size=700x206
2026-12-02 11:45:55 UTC  CROP  P19 P19_c01.jpg scan_box=1378,2046,1590,2127 size=700x267
2026-12-02 11:45:55 UTC  CROP  P20 P20_c01.jpg scan_box=684,2235,866,2310 size=700x288
2026-12-02 11:45:56 UTC  CROP  P20 P20_c02.jpg scan_box=1037,2152,1639,2347 size=700x227
2026-12-02 11:47:14 UTC  READINGS  places=16 letters=32 seen_sha256=c782d6bb7e30143f3c0c3c76d4e40931b769bae7323adae1fcf6487681341759
2026-12-02 11:48:18 UTC  CROP  X01 X01_c01.jpg scan_box=694,88,756,147 size=700x666 on=G01
2026-12-02 11:48:18 UTC  CROP  X02 X02_c01.jpg scan_box=799,328,896,413 size=700x613 on=G01
2026-12-02 11:50:02 UTC  APPLY  places=16 changed=12 page_sha256=fa8db7fafb1e501f757c4f1fb59dabc55d695b2424a32d4e2cdb624395071d51 answers_sha256=86f8e1ac29c7915762eb0ceb15018d836ddb1c9ac7c098a9e3db995e09d90f9b unknown_commands=0
2026-12-02 11:50:03 UTC  DONE  all conditions hold
2026-12-02 12:07:18 UTC  DONE  all conditions hold
```
