# How the run worked: Q76_10_76_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_10_76_059

Page: cote 76, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:30:42 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=19
2026-12-02 09:33:05 UTC  CROP  P01 P01_c01.jpg scan_box=391,88,490,159 size=700x502
2026-12-02 09:33:05 UTC  CROP  P02 P02_c01.jpg scan_box=558,84,837,158 size=700x186
2026-12-02 09:33:05 UTC  CROP  P03 P03_c01.jpg scan_box=1472,105,1544,172 size=700x651
2026-12-02 09:33:05 UTC  CROP  P04 P04_c01.jpg scan_box=322,166,457,234 size=700x353
2026-12-02 09:33:05 UTC  CROP  P05 P05_c01.jpg scan_box=1124,409,1498,501 size=700x172
2026-12-02 09:33:05 UTC  CROP  P06 P06_c01.jpg scan_box=1496,436,1558,507 size=611x700
2026-12-02 09:33:06 UTC  CROP  P08 P08_c01.jpg scan_box=463,666,800,849 size=700x380
2026-12-02 09:33:06 UTC  CROP  P08 P08_c02.jpg scan_box=831,650,1007,814 size=700x652
2026-12-02 09:33:06 UTC  CROP  P08 P08_c03.jpg scan_box=647,810,977,928 size=700x250
2026-12-02 09:33:06 UTC  CROP  P10 P10_c01.jpg scan_box=582,1044,875,1119 size=700x179
2026-12-02 09:33:06 UTC  CROP  P11 P11_c01.jpg scan_box=740,1142,1052,1216 size=700x166
2026-12-02 09:33:06 UTC  CROP  P12 P12_c01.jpg scan_box=1211,1280,1663,1415 size=700x209
2026-12-02 09:33:07 UTC  CROP  P13 P13_c01.jpg scan_box=430,1440,602,1501 size=700x248
2026-12-02 09:33:07 UTC  CROP  P14 P14_c01.jpg scan_box=643,1501,1036,1586 size=700x151
2026-12-02 09:33:07 UTC  CROP  P14 P14_c02.jpg scan_box=636,1584,1067,1660 size=700x123
2026-12-02 09:33:07 UTC  CROP  P15 P15_c01.jpg scan_box=606,1731,996,1917 size=700x334
2026-12-02 09:33:07 UTC  CROP  P16 P16_c01.jpg scan_box=1202,1904,1379,2034 size=700x514
2026-12-02 09:33:07 UTC  CROP  P19 P19_c01.jpg scan_box=1247,2212,1615,2341 size=700x245
2026-12-02 09:33:08 UTC  CROP  P21 P21_c01.jpg scan_box=1179,834,1602,1004 size=700x281 on=G03
2026-12-02 09:33:08 UTC  CROP  P21 P21_c02.jpg scan_box=1180,980,1663,1215 size=700x341 on=G04
2026-12-02 09:33:08 UTC  CROP  P22 P22_c01.jpg scan_box=1246,1473,1525,1572 size=700x248 on=G05
2026-12-02 09:33:08 UTC  CROP  P22 P22_c02.jpg scan_box=1260,1534,1667,1768 size=700x402 on=G05
2026-12-02 09:33:08 UTC  CROP  X01 X01_c01.jpg scan_box=321,2147,520,2222 size=700x264 on=G06
2026-12-02 09:36:12 UTC  READINGS  places=18 letters=34 seen_sha256=f2244cdbf8e36a9eeb9467356dda03bd78d14745614a43c5384a64ec058acae1
2026-12-02 09:41:32 UTC  APPLY  places=18 changed=9 page_sha256=f74af07e400aac8141b378e058b1f518bab87c0969ae7546530794e07c97ddfa answers_sha256=29abe261a36bb8c9ed1e0adb71c67785f81c0e6a7a8325b769c48066cbd16a3c unknown_commands=0
2026-12-02 09:41:32 UTC  DONE  all conditions hold
2026-12-02 09:53:43 UTC  DONE  all conditions hold
```
