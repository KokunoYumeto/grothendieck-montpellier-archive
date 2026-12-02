# How the run worked: Q134x2_17_134-2_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_17_134-2_006

Page: cote 134-2, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:09:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 10 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 4 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:41 UTC  PLACES  places=26 pictures=8 his=0 placed_by_map=30
2026-12-02 08:49:38 UTC  CROP  P01 P01_c01.jpg scan_box=664,114,792,163 size=700x268
2026-12-02 08:49:38 UTC  CROP  P02 P02_c01.jpg scan_box=902,167,1043,219 size=700x258
2026-12-02 08:49:38 UTC  CROP  P03 P03_c01.jpg scan_box=336,197,570,272 size=700x224
2026-12-02 08:49:38 UTC  CROP  P05 P05_c01.jpg scan_box=698,378,923,437 size=700x184
2026-12-02 08:49:38 UTC  CROP  P06 P06_c01.jpg scan_box=347,483,410,529 size=700x511
2026-12-02 08:49:39 UTC  CROP  P08 P08_c01.jpg scan_box=833,484,1032,539 size=700x193
2026-12-02 08:49:39 UTC  CROP  P09 P09_c01.jpg scan_box=1051,476,1291,535 size=700x172
2026-12-02 08:49:39 UTC  CROP  P10 P10_c01.jpg scan_box=357,530,447,595 size=700x506
2026-12-02 08:49:39 UTC  CROP  P11 P11_c01.jpg scan_box=1117,535,1337,593 size=700x185
2026-12-02 08:49:39 UTC  CROP  P12 P12_c01.jpg scan_box=352,717,421,765 size=700x487
2026-12-02 08:49:39 UTC  CROP  P14 P14_c01.jpg scan_box=578,703,910,760 size=700x120
2026-12-02 08:49:39 UTC  CROP  P15 P15_c01.jpg scan_box=1494,900,1673,947 size=700x184
2026-12-02 08:49:40 UTC  CROP  P17 P17_c01.jpg scan_box=1112,1053,1488,1114 size=700x114
2026-12-02 08:49:40 UTC  CROP  P18 P18_c01.jpg scan_box=1058,1230,1665,1303 size=700x84
2026-12-02 08:49:40 UTC  CROP  P19 P19_c01.jpg scan_box=345,1415,423,1474 size=700x529
2026-12-02 08:49:40 UTC  CROP  P20 P20_c01.jpg scan_box=1127,1404,1222,1473 size=700x508
2026-12-02 08:49:40 UTC  CROP  P21 P21_c01.jpg scan_box=1459,1406,1557,1471 size=700x464
2026-12-02 08:49:40 UTC  CROP  P22 P22_c01.jpg scan_box=1554,1417,1678,1477 size=700x339
2026-12-02 08:49:41 UTC  CROP  P23 P23_c01.jpg scan_box=342,1525,416,1576 size=700x482
2026-12-02 08:49:41 UTC  CROP  P27 P27_c01.jpg scan_box=219,1678,302,1733 size=700x464
2026-12-02 08:49:41 UTC  CROP  P28 P28_c01.jpg scan_box=1027,1686,1109,1751 size=700x555
2026-12-02 08:49:41 UTC  CROP  P30 P30_c01.jpg scan_box=220,1938,305,2003 size=700x535
2026-12-02 08:49:41 UTC  CROP  P44 P44_c01.jpg scan_box=1405,1562,1671,1665 size=700x271 on=G07
2026-12-02 08:51:30 UTC  READINGS  places=26 letters=49 seen_sha256=e1463e44fa4dee2589ec450e9224229d1691d21b83446cbe4ed7ea708ab782a8
2026-12-02 08:52:58 UTC  CROP  X01 X01_c01.jpg scan_box=180,1061,301,1294 size=364x700 on=G05
2026-12-02 08:54:32 UTC  CROP  X02 X02_c01.jpg scan_box=344,1896,406,1948 size=700x587 on=G08
2026-12-02 08:55:58 UTC  APPLY  places=26 changed=19 page_sha256=18295849d6ddf3395f635e50e73745d130851784a74a47d99d6ef6cdb22c56dc answers_sha256=554292c8d8cd8ba69e323ec4cf791296e4e065eaf15059109a4bd669191ea832 unknown_commands=0
2026-12-02 08:55:58 UTC  DONE  all conditions hold
2026-12-02 09:08:10 UTC  APPLY  places=26 changed=20 page_sha256=86f1bad802d5c38e10d2ff138c7f6c01a1af0134158f3d312842713b34208bad answers_sha256=7ca5ab24af2e05b8e23a3ee80c6fdef3249b6721df45d713dd2258c5169d0583 unknown_commands=0
2026-12-02 09:08:10 UTC  DONE  all conditions hold
2026-12-02 09:09:34 UTC  DONE  all conditions hold
```
