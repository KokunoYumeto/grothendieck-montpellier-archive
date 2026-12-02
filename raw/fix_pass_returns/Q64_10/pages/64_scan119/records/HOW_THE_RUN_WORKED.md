# How the run worked: Q64_10_64_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_10_64_119

Page: cote 64, scan 119. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:12 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=19
2026-12-02 12:00:33 UTC  CROP  P01 P01_c01.jpg scan_box=688,59,821,145 size=700x453
2026-12-02 12:00:33 UTC  CROP  P02 P02_c01.jpg scan_box=287,155,396,237 size=700x527
2026-12-02 12:00:34 UTC  CROP  P03 P03_c01.jpg scan_box=462,151,555,242 size=700x685
2026-12-02 12:00:34 UTC  CROP  P04 P04_c01.jpg scan_box=460,238,792,361 size=700x259
2026-12-02 12:00:34 UTC  CROP  P04 P04_c02.jpg scan_box=894,222,1179,338 size=700x285
2026-12-02 12:00:34 UTC  CROP  P04 P04_c03.jpg scan_box=1175,231,1645,372 size=700x210
2026-12-02 12:00:35 UTC  CROP  P06 P06_c01.jpg scan_box=1258,434,1336,512 size=700x700
2026-12-02 12:00:35 UTC  CROP  P07 P07_c01.jpg scan_box=996,521,1069,595 size=691x700
2026-12-02 12:00:35 UTC  CROP  P09 P09_c01.jpg scan_box=526,932,744,1124 size=700x617
2026-12-02 12:00:35 UTC  CROP  P09 P09_c02.jpg scan_box=792,916,1192,1124 size=700x364
2026-12-02 12:00:35 UTC  CROP  P10 P10_c01.jpg scan_box=372,1126,706,1233 size=700x224
2026-12-02 12:00:36 UTC  CROP  P12 P12_c01.jpg scan_box=884,1147,1386,1470 size=700x450
2026-12-02 12:00:36 UTC  CROP  P13 P13_c01.jpg scan_box=609,1721,1020,1846 size=700x213
2026-12-02 12:00:36 UTC  CROP  P16 P16_c01.jpg scan_box=1226,1891,1479,1988 size=700x268
2026-12-02 12:00:36 UTC  CROP  P18 P18_c01.jpg scan_box=126,2178,281,2268 size=700x406 on=G05
2026-12-02 12:00:36 UTC  CROP  P19 P19_c01.jpg scan_box=298,2116,626,2345 size=700x489
2026-12-02 12:00:37 UTC  CROP  P19 P19_c02.jpg scan_box=633,2103,1046,2362 size=700x439
2026-12-02 12:00:37 UTC  CROP  P19 P19_c03.jpg scan_box=1127,2016,1522,2339 size=700x572
2026-12-02 12:03:02 UTC  READINGS  places=15 letters=30 seen_sha256=2f7c2d253df6ed0307ed859cc6c59b8107c7f2afe203624e907d55c03d87e01a
2026-12-02 12:04:52 UTC  CROP  X01 X01_c01.jpg scan_box=1387,1631,1487,1722 size=700x637 on=G04
2026-12-02 12:04:52 UTC  CROP  P13 P13_c02.jpg scan_box=213,1768,322,1861 size=700x597
2026-12-02 12:04:53 UTC  CROP  P19 P19_c04.jpg scan_box=1225,2006,1411,2075 size=700x260
2026-12-02 12:07:44 UTC  APPLY  places=15 changed=7 page_sha256=b13c7d22c05ed4196fdc19a76b10a1bfc799a5a985e3541e16607f11c7c1b8d0 answers_sha256=f3d3f033617b5c6a5bf79edbcb77096d8ef49f692e193a3867394bfa8c67e61d unknown_commands=0
2026-12-02 12:07:44 UTC  DONE  all conditions hold
2026-12-02 12:09:34 UTC  DONE  all conditions hold
```
