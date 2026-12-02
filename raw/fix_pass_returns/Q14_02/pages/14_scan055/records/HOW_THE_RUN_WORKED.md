# How the run worked: Q14_02_14_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_02_14_055

Page: cote 14, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:57 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=25
2026-12-02 12:34:34 UTC  CROP  P01 P01_c01.jpg scan_box=250,46,310,122 size=553x700
2026-12-02 12:34:35 UTC  CROP  P02 P02_c01.jpg scan_box=236,138,489,233 size=700x263
2026-12-02 12:34:35 UTC  CROP  P03 P03_c01.jpg scan_box=824,107,1059,217 size=700x328
2026-12-02 12:34:36 UTC  CROP  P04 P04_c01.jpg scan_box=587,258,843,329 size=700x194
2026-12-02 12:34:36 UTC  CROP  P05 P05_c01.jpg scan_box=249,365,427,468 size=700x405
2026-12-02 12:34:37 UTC  CROP  P07 P07_c01.jpg scan_box=1353,367,1599,440 size=700x208
2026-12-02 12:34:37 UTC  CROP  P09 P09_c01.jpg scan_box=1168,449,1551,553 size=700x190
2026-12-02 12:34:38 UTC  CROP  P11 P11_c01.jpg scan_box=691,581,1053,655 size=700x143
2026-12-02 12:34:38 UTC  CROP  P13 P13_c01.jpg scan_box=1093,685,1671,866 size=700x219
2026-12-02 12:34:38 UTC  CROP  P14 P14_c01.jpg scan_box=509,884,1154,964 size=700x87
2026-12-02 12:34:39 UTC  CROP  P18 P18_c01.jpg scan_box=821,1366,896,1459 size=565x700
2026-12-02 12:34:39 UTC  CROP  P19 P19_c01.jpg scan_box=412,1597,529,1675 size=700x467
2026-12-02 12:34:40 UTC  CROP  P20 P20_c01.jpg scan_box=1346,1521,1479,1622 size=700x532
2026-12-02 12:34:40 UTC  CROP  P21 P21_c01.jpg scan_box=253,1688,508,1787 size=700x272
2026-12-02 12:34:41 UTC  CROP  P22 P22_c01.jpg scan_box=1342,1653,1675,1778 size=700x263
2026-12-02 12:34:41 UTC  CROP  P23 P23_c01.jpg scan_box=258,1804,403,1893 size=700x430
2026-12-02 12:34:42 UTC  CROP  P24 P24_c01.jpg scan_box=641,1786,1001,1972 size=700x362
2026-12-02 12:34:42 UTC  CROP  P24 P24_c02.jpg scan_box=1064,1834,1323,1942 size=700x292
2026-12-02 12:34:43 UTC  CROP  P24 P24_c03.jpg scan_box=1482,1831,1666,1926 size=700x361
2026-12-02 12:37:21 UTC  READINGS  places=19 letters=35 seen_sha256=f773af2c5f7ae223ae963b1040c48e5ef8cc53340db0dfad74dbfd57b300bff8
2026-12-02 12:42:19 UTC  APPLY  places=19 changed=13 page_sha256=0dc817f0dfdaecc833900eab18fb714aa20b1e74820c8646d7dfcaecc97cb269 answers_sha256=522dfa6e3c0c9d267ec0f30b5e7bfa98eb69b1000b99dc4f77a8d843cee5eac5 unknown_commands=0
2026-12-02 12:42:20 UTC  DONE  all conditions hold
2026-12-02 12:48:10 UTC  DONE  all conditions hold
```
