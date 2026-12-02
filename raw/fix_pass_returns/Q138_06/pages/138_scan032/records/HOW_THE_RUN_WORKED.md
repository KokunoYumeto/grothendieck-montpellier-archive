# How the run worked: Q138_06_138_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_06_138_032

Page: cote 138, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:42 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=26
2026-12-02 11:42:41 UTC  CROP  P01 P01_c01.jpg scan_box=342,45,521,157 size=700x438
2026-12-02 11:42:42 UTC  CROP  P01 P01_c02.jpg scan_box=533,181,1127,321 size=700x165
2026-12-02 11:42:42 UTC  CROP  P02 P02_c01.jpg scan_box=651,326,1099,462 size=700x212
2026-12-02 11:42:42 UTC  CROP  P02 P02_c02.jpg scan_box=626,472,1275,577 size=700x113
2026-12-02 11:42:42 UTC  CROP  P05 P05_c01.jpg scan_box=277,633,1122,768 size=700x112
2026-12-02 11:42:43 UTC  CROP  P07 P07_c01.jpg scan_box=666,858,1082,960 size=700x172
2026-12-02 11:42:43 UTC  CROP  P08 P08_c01.jpg scan_box=289,1004,490,1076 size=700x251
2026-12-02 11:42:43 UTC  CROP  P09 P09_c01.jpg scan_box=914,1090,1007,1162 size=700x542
2026-12-02 11:42:43 UTC  CROP  P09 P09_c02.jpg scan_box=1022,1037,1214,1160 size=700x448
2026-12-02 11:42:44 UTC  CROP  P10 P10_c01.jpg scan_box=470,1351,611,1426 size=700x372
2026-12-02 11:42:44 UTC  CROP  P11 P11_c01.jpg scan_box=780,1356,873,1416 size=700x452
2026-12-02 11:42:44 UTC  CROP  P14 P14_c01.jpg scan_box=862,1425,1136,1526 size=700x258
2026-12-02 11:42:44 UTC  CROP  P16 P16_c01.jpg scan_box=1331,1414,1574,1513 size=700x285
2026-12-02 11:42:44 UTC  CROP  P19 P19_c01.jpg scan_box=608,1710,818,1785 size=700x250
2026-12-02 11:42:44 UTC  CROP  P23 P23_c01.jpg scan_box=735,1903,1286,1990 size=700x111
2026-12-02 11:42:45 UTC  CROP  P24 P24_c01.jpg scan_box=358,2003,479,2101 size=700x567
2026-12-02 11:42:45 UTC  CROP  P24 P24_c02.jpg scan_box=832,1962,1317,2081 size=700x172
2026-12-02 11:42:45 UTC  CROP  P24 P24_c03.jpg scan_box=1167,2131,1372,2233 size=700x348
2026-12-02 11:42:45 UTC  CROP  P27 P27_c01.jpg scan_box=1253,813,1626,1010 size=700x370 on=G03
2026-12-02 11:44:03 UTC  READINGS  places=16 letters=31 seen_sha256=95343a8322cd5d79dab41f507bb686469de070f22f01ea1218a36d71b37e9483
2026-12-02 11:44:41 UTC  CROP  P24 P24_c04.jpg scan_box=789,2147,1094,2257 size=700x252
2026-12-02 11:47:23 UTC  APPLY  places=16 changed=7 page_sha256=c0333bfadd087880bef863796fcef0f21fa87471496b899ecee481003ec46875 answers_sha256=7a9dcab729cbb6b90df4614d87df9d91faa96da423279e4075961f247519eda1 unknown_commands=0
2026-12-02 11:47:23 UTC  DONE  all conditions hold
2026-12-02 12:11:53 UTC  DONE  all conditions hold
```
