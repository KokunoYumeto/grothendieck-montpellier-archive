# How the run worked: Q108_01_108_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q108_01_108_003

Page: cote 108, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 22 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:36 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=31
2026-12-02 11:39:13 UTC  CROP  P01 P01_c01.jpg scan_box=157,69,286,163 size=700x510
2026-12-02 11:39:14 UTC  CROP  P02 P02_c01.jpg scan_box=773,86,1029,182 size=700x262
2026-12-02 11:39:15 UTC  CROP  P03 P03_c01.jpg scan_box=61,168,187,264 size=700x533
2026-12-02 11:39:15 UTC  CROP  P06 P06_c01.jpg scan_box=953,197,1112,258 size=700x269
2026-12-02 11:39:16 UTC  CROP  P07 P07_c01.jpg scan_box=104,370,405,465 size=700x221
2026-12-02 11:39:16 UTC  CROP  P08 P08_c01.jpg scan_box=109,465,403,562 size=700x231
2026-12-02 11:39:17 UTC  CROP  P09 P09_c01.jpg scan_box=490,466,597,560 size=700x615
2026-12-02 11:39:17 UTC  CROP  P10 P10_c01.jpg scan_box=76,589,261,700 size=700x420
2026-12-02 11:39:18 UTC  CROP  P12 P12_c01.jpg scan_box=567,779,995,895 size=700x190
2026-12-02 11:39:19 UTC  CROP  P12 P12_c02.jpg scan_box=1107,775,1512,898 size=700x213
2026-12-02 11:39:19 UTC  CROP  P16 P16_c01.jpg scan_box=235,992,528,1099 size=700x256
2026-12-02 11:39:20 UTC  CROP  P17 P17_c01.jpg scan_box=558,978,824,1084 size=700x279
2026-12-02 11:39:20 UTC  CROP  P17 P17_c02.jpg scan_box=840,980,1047,1113 size=700x450
2026-12-02 11:39:56 UTC  CROP  P15 P15_c01.jpg scan_box=1278,907,1500,987 size=700x252
2026-12-02 11:39:56 UTC  CROP  P19 P19_c01.jpg scan_box=176,1179,612,1332 size=700x246
2026-12-02 11:39:56 UTC  CROP  P20 P20_c01.jpg scan_box=903,1241,1007,1301 size=700x404
2026-12-02 11:39:57 UTC  CROP  P22 P22_c01.jpg scan_box=1320,1314,1445,1442 size=684x700
2026-12-02 11:39:57 UTC  CROP  P23 P23_c01.jpg scan_box=240,1459,405,1563 size=700x441
2026-12-02 11:39:58 UTC  CROP  P24 P24_c01.jpg scan_box=271,1589,447,1685 size=700x382
2026-12-02 11:39:58 UTC  CROP  P25 P25_c01.jpg scan_box=1028,1895,1696,2004 size=700x114
2026-12-02 11:39:59 UTC  CROP  P26 P26_c01.jpg scan_box=666,1983,1252,2075 size=700x110
2026-12-02 11:39:59 UTC  CROP  P27 P27_c01.jpg scan_box=197,2176,302,2266 size=700x600
2026-12-02 11:40:00 UTC  CROP  P29 P29_c01.jpg scan_box=739,2239,911,2323 size=700x342
2026-12-02 11:40:00 UTC  CROP  P30 P30_c01.jpg scan_box=1413,2259,1649,2349 size=700x267
2026-12-02 11:40:00 UTC  CROP  P31 P31_c01.jpg scan_box=1534,2354,1610,2401 size=700x433
2026-12-02 11:40:01 UTC  CROP  P33 P33_c01.jpg scan_box=20,939,103,1060 size=480x700 on=G02
2026-12-02 11:41:15 UTC  READINGS  places=25 letters=47 seen_sha256=78b0f30bec478787baf93fc128f60a6d8af1d89fb17ea733303cd2d2aec9f782
2026-12-02 11:43:52 UTC  CROP  P28 P28_c01.jpg scan_box=467,2239,677,2329 size=700x300
2026-12-02 11:43:53 UTC  CROP  X01 X01_c01.jpg scan_box=205,461,405,572 size=700x388 on=G01
2026-12-02 11:43:54 UTC  CROP  P25 P25_c02.jpg scan_box=1151,1897,1702,2071 size=700x221
2026-12-02 11:47:14 UTC  APPLY  places=25 changed=16 page_sha256=e3299d49619044466e364f4b3f411d60ebd7b0023bf7f10e25b009e370917024 answers_sha256=2101176a9bac75f1e7ca8b7f26ba9b357f7e02b067dd7eccebaa184a6d4c2be4 unknown_commands=0
2026-12-02 11:47:15 UTC  DONE  all conditions hold
2026-12-02 12:21:14 UTC  DONE  all conditions hold
```
