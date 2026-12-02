# How the run worked: Q117_01_117_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_01_117_014

Page: cote 117, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:44 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=14
2026-12-02 13:02:28 UTC  CROP  P01 P01_c01.jpg scan_box=1050,80,1222,174 size=700x383
2026-12-02 13:02:28 UTC  CROP  P02 P02_c01.jpg scan_box=1358,78,1511,176 size=700x448
2026-12-02 13:02:28 UTC  CROP  P03 P03_c01.jpg scan_box=532,600,658,761 size=548x700
2026-12-02 13:02:29 UTC  CROP  P03 P03_c02.jpg scan_box=691,599,1007,800 size=700x445
2026-12-02 13:02:29 UTC  CROP  P06 P06_c01.jpg scan_box=608,1117,916,1242 size=700x284
2026-12-02 13:02:29 UTC  CROP  P07 P07_c01.jpg scan_box=1195,1115,1513,1185 size=700x154
2026-12-02 13:02:29 UTC  CROP  P08 P08_c01.jpg scan_box=263,1287,866,1415 size=700x149
2026-12-02 13:02:30 UTC  CROP  P09 P09_c01.jpg scan_box=560,1698,731,1829 size=700x536
2026-12-02 13:02:30 UTC  CROP  P10 P10_c01.jpg scan_box=262,1865,397,1990 size=700x648
2026-12-02 13:02:30 UTC  CROP  P11 P11_c01.jpg scan_box=277,2014,455,2131 size=700x460
2026-12-02 13:02:30 UTC  CROP  P13 P13_c01.jpg scan_box=398,2166,779,2300 size=700x246
2026-12-02 13:02:30 UTC  CROP  P15 P15_c01.jpg scan_box=875,1181,1376,1424 size=700x340 on=G03
2026-12-02 13:02:31 UTC  CROP  P16 P16_c01.jpg scan_box=41,1945,787,2323 size=700x355 on=G04
2026-12-02 13:03:11 UTC  CROP  P16 P16_c02.jpg scan_box=40,2045,466,2324 size=700x458 on=G04
2026-12-02 13:03:12 UTC  CROP  P16 P16_c03.jpg scan_box=421,1934,794,2188 size=700x477 on=G04
2026-12-02 13:04:24 UTC  READINGS  places=12 letters=23 seen_sha256=28272a7cf2d712e48bb57b62600a5b8f52b43c2d8f6dbb73b4ab4f5d209b188e
2026-12-02 13:07:26 UTC  APPLY  places=12 changed=3 page_sha256=903a7fe37428da7a021cbacf80922cbb90081f38877bb4adba055c0acdfdacb3 answers_sha256=470cc65d326cc238af31da37d9d68e8b00d5886c6cec7b82d51e74b76a123e80 unknown_commands=0
2026-12-02 13:07:26 UTC  DONE  all conditions hold
2026-12-02 13:28:06 UTC  DONE  all conditions hold
```
