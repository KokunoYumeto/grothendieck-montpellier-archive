# How the run worked: Q119_13_119_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_13_119_143

Page: cote 119, scan 143. Written by tools/done.py from out/progress.log, 2026-12-02 19:22:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 22 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: P08 (none (G05 x1.00)).

## The log

```
2026-12-02 18:59:34 UTC  PLACES  places=22 pictures=12 his=0 placed_by_map=22
2026-12-02 19:01:11 UTC  CROP  P01 P01_c01.jpg scan_box=794,210,864,262 size=700x520
2026-12-02 19:01:12 UTC  CROP  P02 P02_c01.jpg scan_box=1060,283,1210,331 size=700x224
2026-12-02 19:01:12 UTC  CROP  P03 P03_c01.jpg scan_box=1170,319,1523,383 size=700x127
2026-12-02 19:01:13 UTC  CROP  P04 P04_c01.jpg scan_box=313,461,433,508 size=700x274
2026-12-02 19:01:13 UTC  CROP  P05 P05_c01.jpg scan_box=314,500,396,549 size=700x418
2026-12-02 19:01:14 UTC  CROP  P06 P06_c01.jpg scan_box=1526,774,1648,833 size=700x339
2026-12-02 19:01:14 UTC  CROP  P07 P07_c01.jpg scan_box=800,927,954,993 size=700x300
2026-12-02 19:01:15 UTC  CROP  P09 P09_c01.jpg scan_box=1213,996,1335,1068 size=700x413
2026-12-02 19:01:15 UTC  CROP  P10 P10_c01.jpg scan_box=582,1069,689,1138 size=700x451
2026-12-02 19:01:16 UTC  CROP  P11 P11_c01.jpg scan_box=1492,1206,1663,1256 size=700x205
2026-12-02 19:01:16 UTC  CROP  P13 P13_c01.jpg scan_box=980,1273,1211,1343 size=700x212
2026-12-02 19:01:17 UTC  CROP  P14 P14_c01.jpg scan_box=721,1346,1043,1395 size=700x107
2026-12-02 19:01:17 UTC  CROP  P15 P15_c01.jpg scan_box=917,1383,1000,1429 size=700x388
2026-12-02 19:01:18 UTC  CROP  P16 P16_c01.jpg scan_box=331,1418,650,1463 size=700x99
2026-12-02 19:01:19 UTC  CROP  P17 P17_c01.jpg scan_box=153,1554,323,1625 size=700x292
2026-12-02 19:01:19 UTC  CROP  P18 P18_c01.jpg scan_box=1471,1554,1651,1609 size=700x214
2026-12-02 19:01:20 UTC  CROP  P19 P19_c01.jpg scan_box=1271,1626,1658,1702 size=700x137
2026-12-02 19:01:20 UTC  CROP  P20 P20_c01.jpg scan_box=153,1890,372,1944 size=700x173
2026-12-02 19:01:21 UTC  CROP  P21 P21_c01.jpg scan_box=282,2028,508,2083 size=700x170
2026-12-02 19:01:21 UTC  CROP  P22 P22_c01.jpg scan_box=295,2193,530,2249 size=700x167
2026-12-02 19:03:20 UTC  READINGS  places=22 letters=44 seen_sha256=a506c38174a10f8ebba54fff36b2d518afb7fe6e0e373c63e09bb350fd5d88d5
2026-12-02 19:05:15 UTC  CROP  X01 X01_c01.jpg scan_box=1125,317,1524,384 size=700x118 on=G02
2026-12-02 19:05:16 UTC  CROP  X02 X02_c01.jpg scan_box=369,1420,475,1463 size=700x284 on=G08
2026-12-02 19:05:17 UTC  CROP  X03 X03_c01.jpg scan_box=1407,2192,1689,2260 size=700x169 on=page.jpg
2026-12-02 19:05:17 UTC  CROP  X04 X04_c01.jpg scan_box=1501,1412,1665,1463 size=700x218 on=G08
2026-12-02 19:09:07 UTC  APPLY  places=22 changed=7 page_sha256=5fb97c3adf9ebdb448ece7a125c05e150dfe17ebee8e599dd385da54e8bb109d answers_sha256=0eb8506412e73f58bf6c5ee786fd3011828ebbf421379540eae63bb0ce8b1a74 unknown_commands=0
2026-12-02 19:09:07 UTC  DONE  all conditions hold
2026-12-02 19:22:23 UTC  DONE  all conditions hold
```
