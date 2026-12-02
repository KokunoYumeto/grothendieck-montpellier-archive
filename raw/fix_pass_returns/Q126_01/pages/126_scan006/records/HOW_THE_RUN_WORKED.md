# How the run worked: Q126_01_126_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_01_126_006

Page: cote 126, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:50:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:41:42 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=28
2026-12-02 09:42:52 UTC  CROP  P01 P01_c01.jpg scan_box=799,59,917,167 size=700x641
2026-12-02 09:42:53 UTC  CROP  P05 P05_c01.jpg scan_box=648,336,887,417 size=700x237
2026-12-02 09:42:53 UTC  CROP  P06 P06_c01.jpg scan_box=1352,343,1491,419 size=700x383
2026-12-02 09:42:53 UTC  CROP  P09 P09_c01.jpg scan_box=1135,439,1666,563 size=700x163
2026-12-02 09:42:53 UTC  CROP  P11 P11_c01.jpg scan_box=685,729,1065,806 size=700x142
2026-12-02 09:42:53 UTC  CROP  P13 P13_c01.jpg scan_box=989,848,1114,945 size=700x543
2026-12-02 09:42:53 UTC  CROP  P13 P13_c02.jpg scan_box=1278,848,1462,945 size=700x369
2026-12-02 09:42:54 UTC  CROP  P13 P13_c03.jpg scan_box=496,960,823,1069 size=700x233
2026-12-02 09:42:54 UTC  CROP  P14 P14_c01.jpg scan_box=913,932,1490,1046 size=700x138
2026-12-02 09:42:54 UTC  CROP  P15 P15_c01.jpg scan_box=609,1171,850,1273 size=700x296
2026-12-02 09:42:54 UTC  CROP  P20 P20_c01.jpg scan_box=802,1505,1088,1631 size=700x308
2026-12-02 09:42:54 UTC  CROP  P22 P22_c01.jpg scan_box=1300,1514,1645,1615 size=700x205
2026-12-02 09:42:54 UTC  CROP  P26 P26_c01.jpg scan_box=1299,1845,1377,1932 size=628x700
2026-12-02 09:42:54 UTC  CROP  P27 P27_c01.jpg scan_box=1492,1941,1623,1992 size=700x273
2026-12-02 09:42:55 UTC  CROP  P28 P28_c01.jpg scan_box=365,2044,508,2137 size=700x455
2026-12-02 09:42:55 UTC  CROP  P28 P28_c02.jpg scan_box=583,2034,707,2121 size=700x491
2026-12-02 09:44:08 UTC  CROP  X01 X01_c01.jpg scan_box=1032,607,1445,701 size=700x159 on=G01
2026-12-02 09:44:08 UTC  CROP  X02 X02_c01.jpg scan_box=763,1854,925,1936 size=700x354 on=G03
2026-12-02 09:45:18 UTC  READINGS  places=14 letters=28 seen_sha256=e115ace2f2c8fa97d1071100ff0b53395b00ef661851edd0d4050135ae6dada0
2026-12-02 09:48:37 UTC  APPLY  places=14 changed=7 page_sha256=9de940a0cfb1ebd35c656c2d624def451c1fd99266161edf7da438c46ecb170e answers_sha256=cf1ac22f81b6e1b615215b7b13fec1cdd0eca29aee900fea1e31189a64a36df5 unknown_commands=0
2026-12-02 09:48:38 UTC  DONE  all conditions hold
2026-12-02 09:50:19 UTC  DONE  all conditions hold
```
