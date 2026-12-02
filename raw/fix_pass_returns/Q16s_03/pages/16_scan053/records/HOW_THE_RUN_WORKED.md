# How the run worked: Q16s_03_16_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_03_16_053

Page: cote 16, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 16:24:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:17 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=34
2026-12-02 15:58:38 UTC  CROP  P01 P01_c01.jpg scan_box=1284,48,1448,128 size=700x341
2026-12-02 15:58:38 UTC  CROP  P02 P02_c01.jpg scan_box=953,137,1429,229 size=700x135
2026-12-02 15:58:38 UTC  CROP  P03 P03_c01.jpg scan_box=878,312,1391,439 size=700x173
2026-12-02 15:58:38 UTC  CROP  P08 P08_c01.jpg scan_box=806,511,1025,592 size=700x259
2026-12-02 15:58:38 UTC  CROP  P09 P09_c01.jpg scan_box=196,590,564,719 size=700x245
2026-12-02 15:58:38 UTC  CROP  P13 P13_c01.jpg scan_box=1429,791,1646,874 size=700x268
2026-12-02 15:58:38 UTC  CROP  P15 P15_c01.jpg scan_box=220,1250,436,1343 size=700x301
2026-12-02 15:58:39 UTC  CROP  P16 P16_c01.jpg scan_box=525,1244,623,1331 size=700x621
2026-12-02 15:58:39 UTC  CROP  P17 P17_c01.jpg scan_box=922,1268,1032,1352 size=700x535
2026-12-02 15:58:39 UTC  CROP  P19 P19_c01.jpg scan_box=736,1294,873,1375 size=700x414
2026-12-02 15:58:39 UTC  CROP  P19 P19_c02.jpg scan_box=606,1340,1085,1451 size=700x162
2026-12-02 15:59:28 UTC  CROP  P17 P17_c02.jpg scan_box=921,1227,1042,1293 size=700x382
2026-12-02 15:59:29 UTC  CROP  P20 P20_c01.jpg scan_box=1181,1290,1641,1392 size=700x155
2026-12-02 15:59:29 UTC  CROP  P23 P23_c01.jpg scan_box=1271,1371,1650,1452 size=700x150
2026-12-02 15:59:29 UTC  CROP  P27 P27_c01.jpg scan_box=219,1676,650,1770 size=700x153
2026-12-02 15:59:29 UTC  CROP  P29 P29_c01.jpg scan_box=232,1844,627,1991 size=700x261
2026-12-02 15:59:29 UTC  CROP  P31 P31_c01.jpg scan_box=243,1965,630,2105 size=700x253
2026-12-02 15:59:30 UTC  CROP  P32 P32_c01.jpg scan_box=627,1982,683,2052 size=560x700
2026-12-02 15:59:30 UTC  CROP  P19 P19_c03.jpg scan_box=611,1352,735,1434 size=700x463
2026-12-02 16:00:52 UTC  READINGS  places=13 letters=13 seen_sha256=87fd17fbc9d543c8b64dfea56f10af85860dcc792b9ca6daf3957713b9348fcb
2026-12-02 16:04:54 UTC  CROP  X01 X01_c01.jpg scan_box=1183,158,1293,215 size=700x363 on=G01
2026-12-02 16:23:11 UTC  APPLY  places=13 changed=9 page_sha256=3058d1d7d9fde9588ee4d26c7db0023080a905ced931897c42f96e20713139a1 answers_sha256=4f3b48ca4ee7ffc90780ef53b251d503ca8fa25e489a86a5765beb7ad38886e5 unknown_commands=0
2026-12-02 16:23:11 UTC  DONE  all conditions hold
2026-12-02 16:24:00 UTC  DONE  all conditions hold
```
