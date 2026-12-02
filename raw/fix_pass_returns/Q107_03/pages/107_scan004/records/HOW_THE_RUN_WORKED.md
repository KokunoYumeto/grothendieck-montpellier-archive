# How the run worked: Q107_03_107_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_03_107_004

Page: cote 107, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 19:43:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:36:25 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=14
2026-12-02 19:37:57 UTC  CROP  P01 P01_c01.jpg scan_box=699,101,1161,243 size=700x215
2026-12-02 19:37:57 UTC  CROP  P02 P02_c01.jpg scan_box=143,136,449,464 size=653x700
2026-12-02 19:37:58 UTC  CROP  P03 P03_c01.jpg scan_box=502,385,892,472 size=700x156
2026-12-02 19:37:59 UTC  CROP  P03 P03_c02.jpg scan_box=1470,370,1747,485 size=700x291
2026-12-02 19:37:59 UTC  CROP  P03 P03_c03.jpg scan_box=1538,245,2176,377 size=700x145 on=G01
2026-12-02 19:37:59 UTC  CROP  P03 P03_c04.jpg scan_box=646,690,1341,867 size=700x178
2026-12-02 19:38:00 UTC  CROP  P04 P04_c01.jpg scan_box=1230,1036,1549,1111 size=700x165
2026-12-02 19:38:01 UTC  CROP  P05 P05_c01.jpg scan_box=1010,1102,1240,1221 size=700x362
2026-12-02 19:38:01 UTC  CROP  P06 P06_c01.jpg scan_box=164,1204,443,1267 size=700x158
2026-12-02 19:38:02 UTC  CROP  P07 P07_c01.jpg scan_box=541,1277,1167,1360 size=700x93
2026-12-02 19:38:04 UTC  CROP  P07 P07_c02.jpg scan_box=666,1408,1334,1569 size=700x169
2026-12-02 19:38:05 UTC  CROP  P08 P08_c01.jpg scan_box=1541,1277,2100,1362 size=700x106
2026-12-02 19:38:06 UTC  CROP  P10 P10_c01.jpg scan_box=757,1622,989,1724 size=700x308
2026-12-02 19:38:07 UTC  CROP  P11 P11_c01.jpg scan_box=1412,1706,1977,1823 size=700x145
2026-12-02 19:38:08 UTC  CROP  P13 P13_c01.jpg scan_box=684,1866,1047,2038 size=700x332
2026-12-02 19:38:09 UTC  CROP  P13 P13_c02.jpg scan_box=1530,2265,1811,2364 size=700x247
2026-12-02 19:38:09 UTC  CROP  P14 P14_c01.jpg scan_box=829,2735,1670,2870 size=700x112
2026-12-02 19:38:10 UTC  CROP  P15 P15_c01.jpg scan_box=1668,698,2206,1033 size=700x436 on=G02
2026-12-02 19:38:11 UTC  CROP  P16 P16_c01.jpg scan_box=1784,1618,2213,1721 size=700x168 on=G04
2026-12-02 19:39:21 UTC  READINGS  places=16 letters=29 seen_sha256=7796d11a38f38ac3d050d6fe60e6c5aeed9db05dfbcccd906da72faee602a47a
2026-12-02 19:39:51 UTC  CROP  P10 P10_c02.jpg scan_box=1003,1615,1492,1727 size=700x160
2026-12-02 19:39:52 UTC  CROP  P13 P13_c03.jpg scan_box=1192,1862,1573,2003 size=700x259
2026-12-02 19:39:53 UTC  CROP  P14 P14_c02.jpg scan_box=1565,2613,1909,2700 size=700x177
2026-12-02 19:39:54 UTC  CROP  P15 P15_c02.jpg scan_box=1394,913,2053,1036 size=700x131 on=G02
2026-12-02 19:39:54 UTC  CROP  P16 P16_c02.jpg scan_box=362,1427,443,1501 size=700x640 on=G03
2026-12-02 19:41:13 UTC  CROP  P15 P15_c03.jpg scan_box=1828,945,2133,1046 size=700x232 on=G03
2026-12-02 19:43:19 UTC  APPLY  places=16 changed=9 page_sha256=d4d91886cc3f887661a7b8388018d3506fd7d50f6ab02fb317d0723661cfe433 answers_sha256=ea28f914f892f9c36fae6551af027ad569eb55c6a75556fc3d8f5553d97d28b7 unknown_commands=0
2026-12-02 19:43:20 UTC  DONE  all conditions hold
```
