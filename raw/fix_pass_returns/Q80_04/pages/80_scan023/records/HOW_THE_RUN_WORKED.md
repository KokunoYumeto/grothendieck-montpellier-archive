# How the run worked: Q80_04_80_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_04_80_023

Page: cote 80, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| PLAIN | 3 |
| SENSE | 5 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 21 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 2 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: P02 (none (G01 x0.71)), P05 (none (G01 x0.71)).

## The log

```
2026-12-02 08:28:04 UTC  PLACES  places=30 pictures=4 his=0 placed_by_map=29
2026-12-02 08:29:20 UTC  CROP  P03 P03_c01.jpg scan_box=837,141,915,217 size=700x682
2026-12-02 08:29:21 UTC  CROP  P04 P04_c01.jpg scan_box=1448,158,1668,246 size=700x280
2026-12-02 08:29:21 UTC  CROP  P06 P06_c01.jpg scan_box=154,306,248,383 size=700x573
2026-12-02 08:29:22 UTC  CROP  P07 P07_c01.jpg scan_box=222,409,358,493 size=700x432
2026-12-02 08:29:22 UTC  CROP  P08 P08_c01.jpg scan_box=711,358,1004,483 size=700x299
2026-12-02 08:29:22 UTC  CROP  P09 P09_c01.jpg scan_box=1178,400,1609,477 size=700x125
2026-12-02 08:29:23 UTC  CROP  P10 P10_c01.jpg scan_box=1006,479,1271,572 size=700x246
2026-12-02 08:29:23 UTC  CROP  P11 P11_c01.jpg scan_box=1294,464,1668,558 size=700x176
2026-12-02 08:29:23 UTC  CROP  P13 P13_c01.jpg scan_box=488,601,681,686 size=700x308
2026-12-02 08:29:24 UTC  CROP  P14 P14_c01.jpg scan_box=614,721,857,795 size=700x213
2026-12-02 08:29:24 UTC  CROP  P15 P15_c01.jpg scan_box=451,805,1077,900 size=700x106
2026-12-02 08:29:25 UTC  CROP  P17 P17_c01.jpg scan_box=153,1029,244,1107 size=700x600
2026-12-02 08:29:25 UTC  CROP  P18 P18_c01.jpg scan_box=242,1108,420,1276 size=700x661
2026-12-02 08:29:26 UTC  CROP  P19 P19_c01.jpg scan_box=451,1328,555,1423 size=700x639
2026-12-02 08:29:26 UTC  CROP  P20 P20_c01.jpg scan_box=712,1329,935,1430 size=700x317
2026-12-02 08:29:26 UTC  CROP  P21 P21_c01.jpg scan_box=450,1442,743,1523 size=700x194
2026-12-02 08:29:27 UTC  CROP  P22 P22_c01.jpg scan_box=1218,1423,1433,1522 size=700x322
2026-12-02 08:29:27 UTC  CROP  P23 P23_c01.jpg scan_box=453,1519,577,1615 size=700x542
2026-12-02 08:29:28 UTC  CROP  P24 P24_c01.jpg scan_box=1102,1502,1219,1591 size=700x532
2026-12-02 08:29:28 UTC  CROP  P25 P25_c01.jpg scan_box=991,1574,1075,1674 size=588x700
2026-12-02 08:29:28 UTC  CROP  P26 P26_c01.jpg scan_box=262,1740,441,1880 size=700x547
2026-12-02 08:29:29 UTC  CROP  P27 P27_c01.jpg scan_box=530,1722,1248,1832 size=700x107
2026-12-02 08:29:29 UTC  CROP  P29 P29_c01.jpg scan_box=290,2091,964,2197 size=700x110
2026-12-02 08:29:30 UTC  CROP  P34 P34_c01.jpg scan_box=43,434,351,614 size=700x409
2026-12-02 08:29:30 UTC  CROP  P35 P35_c01.jpg scan_box=15,1747,283,1887 size=700x366
2026-12-02 08:29:31 UTC  CROP  P36 P36_c01.jpg scan_box=39,1891,319,2039 size=700x370
2026-12-02 08:31:06 UTC  READINGS  places=30 letters=60 seen_sha256=5128775a3f937e02808d13e2bbd11717edb909d922c6f61e8491ed92ca441032
2026-12-02 08:33:00 UTC  CROP  X01 X01_c01.jpg scan_box=1454,1402,1667,1511 size=700x358 on=G03
2026-12-02 08:33:01 UTC  CROP  P34 P34_c02.jpg scan_box=39,1891,319,2039 size=700x370
2026-12-02 08:33:01 UTC  CROP  P35 P35_c02.jpg scan_box=31,1109,283,1392 size=623x700
2026-12-02 08:33:02 UTC  CROP  P18 P18_c02.jpg scan_box=1450,965,1528,1039 size=700x664
2026-12-02 08:35:19 UTC  APPLY  places=30 changed=12 page_sha256=2913849d4f26a042ac7e5d41630a9e616f9f3caaa27b0d736ddcd45e36577303 answers_sha256=f544f0969324e2da18dad5077b8bf9f99741cf41327114c1323d36a84e76b9af unknown_commands=0
2026-12-02 08:35:19 UTC  DONE  all conditions hold
2026-12-02 08:50:53 UTC  APPLY  places=30 changed=12 page_sha256=227d4cece72509d2a64e494e5eedb9089f585e36a3055927aa3fb5d3283f65be answers_sha256=941ad3e4dbc0bffee7af06e3805b7cb32761f8568f60783972e36d1dbaa5c48f unknown_commands=0
2026-12-02 08:50:54 UTC  DONE  all conditions hold
2026-12-02 09:03:55 UTC  APPLY  places=30 changed=12 page_sha256=227d4cece72509d2a64e494e5eedb9089f585e36a3055927aa3fb5d3283f65be answers_sha256=8af097a3cec5370297bb10dd6f2a6c84a34c7200fa7b1a55c0dc1eab57630e49 unknown_commands=0
2026-12-02 09:03:55 UTC  DONE  all conditions hold
2026-12-02 09:05:48 UTC  DONE  all conditions hold
```
