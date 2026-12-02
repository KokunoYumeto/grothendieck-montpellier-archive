# How the run worked: Q156x4s_03_156-4_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_03_156-4_034

Page: cote 156-4, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:39 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=30
2026-12-02 15:57:48 UTC  CROP  P01 P01_c01.jpg scan_box=1092,244,1598,383 size=700x192
2026-12-02 15:57:48 UTC  CROP  P02 P02_c01.jpg scan_box=445,391,577,491 size=700x530
2026-12-02 15:57:48 UTC  CROP  P03 P03_c01.jpg scan_box=191,517,523,610 size=700x196
2026-12-02 15:57:48 UTC  CROP  P04 P04_c01.jpg scan_box=1193,509,1601,604 size=700x163
2026-12-02 15:57:49 UTC  CROP  P05 P05_c01.jpg scan_box=243,877,619,988 size=700x207
2026-12-02 15:57:49 UTC  CROP  P07 P07_c01.jpg scan_box=622,1037,849,1114 size=700x237
2026-12-02 15:57:49 UTC  CROP  P08 P08_c01.jpg scan_box=257,1098,475,1230 size=700x424
2026-12-02 15:57:49 UTC  CROP  P22 P22_c01.jpg scan_box=263,1491,566,1605 size=700x263
2026-12-02 15:57:49 UTC  CROP  P23 P23_c01.jpg scan_box=1146,1419,1472,1555 size=700x292
2026-12-02 15:57:50 UTC  CROP  P24 P24_c01.jpg scan_box=1486,1459,1614,1529 size=700x383 on=G04
2026-12-02 15:57:50 UTC  CROP  P25 P25_c01.jpg scan_box=600,1543,779,1642 size=700x387 on=G04
2026-12-02 15:57:50 UTC  CROP  P26 P26_c01.jpg scan_box=1469,1528,1631,1636 size=700x467 on=G04
2026-12-02 15:57:50 UTC  CROP  P27 P27_c01.jpg scan_box=1295,1612,1481,1702 size=700x339 on=G04
2026-12-02 15:57:50 UTC  CROP  P28 P28_c01.jpg scan_box=268,1745,844,1848 size=700x125 on=G04
2026-12-02 15:57:50 UTC  CROP  P34 P34_c01.jpg scan_box=982,1863,1165,1961 size=700x375
2026-12-02 15:57:51 UTC  CROP  P35 P35_c01.jpg scan_box=432,2000,732,2092 size=700x215
2026-12-02 15:57:51 UTC  CROP  P36 P36_c01.jpg scan_box=983,1943,1601,2049 size=700x120
2026-12-02 15:57:51 UTC  CROP  P37 P37_c01.jpg scan_box=300,2169,965,2345 size=700x185
2026-12-02 15:57:51 UTC  CROP  P39 P39_c01.jpg scan_box=10,904,281,1212 size=616x700
2026-12-02 15:57:51 UTC  CROP  P40 P40_c01.jpg scan_box=19,1210,449,1687 size=631x700
2026-12-02 15:58:57 UTC  CROP  X01 X01_c01.jpg scan_box=1362,421,1479,481 size=700x359 on=G01
2026-12-02 16:00:15 UTC  READINGS  places=20 letters=27 seen_sha256=3f303c4a842491cb8d5805e4627528c6d393ba602c90b71439379900ddc44b99
2026-12-02 16:02:00 UTC  CROP  X02 X02_c01.jpg scan_box=566,1822,749,1935 size=700x432 on=G04
2026-12-02 16:02:00 UTC  CROP  X03 X03_c01.jpg scan_box=896,1773,1172,1897 size=700x314 on=G04
2026-12-02 16:02:00 UTC  CROP  X04 X04_c01.jpg scan_box=464,1944,617,2031 size=700x398 on=G04
2026-12-02 16:03:47 UTC  APPLY  places=20 changed=19 page_sha256=6ad43ee614744c12d5e4b8296afd8b1a5f4b0e27b25ffe44e3f3789d311672e5 answers_sha256=365257c4aa21d7091106e5858e8fee704b12e8a917886b1c20561e64392b6c9a unknown_commands=0
2026-12-02 16:03:47 UTC  DONE  all conditions hold
```
