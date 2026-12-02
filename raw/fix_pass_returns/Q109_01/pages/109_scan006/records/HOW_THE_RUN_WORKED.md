# How the run worked: Q109_01_109_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q109_01_109_006

Page: cote 109, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 19:56:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:43:06 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=13
2026-12-02 19:45:33 UTC  CROP  P01 P01_c01.jpg scan_box=134,162,507,255 size=700x175
2026-12-02 19:45:34 UTC  CROP  P02 P02_c01.jpg scan_box=21,276,380,350 size=700x144
2026-12-02 19:45:35 UTC  CROP  P03 P03_c01.jpg scan_box=20,337,197,392 size=700x218
2026-12-02 19:45:35 UTC  CROP  P04 P04_c01.jpg scan_box=646,396,1093,489 size=700x146
2026-12-02 19:45:36 UTC  CROP  P05 P05_c01.jpg scan_box=1459,460,1537,548 size=620x700
2026-12-02 19:45:36 UTC  CROP  P05 P05_c02.jpg scan_box=202,451,709,593 size=700x196
2026-12-02 19:45:36 UTC  CROP  P05 P05_c03.jpg scan_box=1104,500,1537,631 size=700x212
2026-12-02 19:45:37 UTC  CROP  P06 P06_c01.jpg scan_box=313,701,779,938 size=700x356
2026-12-02 19:45:37 UTC  CROP  P07 P07_c01.jpg scan_box=1042,1027,1456,1117 size=700x152 on=G03
2026-12-02 19:45:38 UTC  CROP  P08 P08_c01.jpg scan_box=33,1150,259,1229 size=700x245
2026-12-02 19:45:38 UTC  CROP  P09 P09_c01.jpg scan_box=647,1185,1023,1341 size=700x290
2026-12-02 19:45:38 UTC  CROP  P10 P10_c01.jpg scan_box=1007,1558,1119,1607 size=700x306
2026-12-02 19:45:39 UTC  CROP  P11 P11_c01.jpg scan_box=29,2064,148,2114 size=700x294
2026-12-02 19:45:39 UTC  CROP  P14 P14_c01.jpg scan_box=1339,1348,1444,1479 size=561x700 on=page.jpg
2026-12-02 19:47:51 UTC  CROP  P14 P14_c02.jpg scan_box=1331,2065,1455,2204 size=624x700 on=page.jpg
2026-12-02 19:48:33 UTC  READINGS  places=14 letters=27 seen_sha256=7463f5f511c64cdc70cdb84a4a799d359738b319dc61e5884bbaf53cb246ea36
2026-12-02 19:50:37 UTC  CROP  P04 P04_c02.jpg scan_box=838,317,1118,410 size=700x232
2026-12-02 19:50:38 UTC  CROP  P05 P05_c04.jpg scan_box=232,574,701,675 size=700x151
2026-12-02 19:50:38 UTC  CROP  P05 P05_c05.jpg scan_box=1332,496,1533,618 size=700x425
2026-12-02 19:50:39 UTC  CROP  P14 P14_c03.jpg scan_box=1425,430,1473,485 size=611x700 on=G01
2026-12-02 19:55:41 UTC  APPLY  places=14 changed=6 page_sha256=f62b9ff134b4c18756d6d08da595929a4fb25676db4536ca6ad6d4f1e3a19f90 answers_sha256=6fdd10c7ea203e2acacd917fbd45be4ae179ce9cd458f2755d54e455730f6837 unknown_commands=0
2026-12-02 19:55:42 UTC  DONE  all conditions hold
2026-12-02 19:56:28 UTC  DONE  all conditions hold
```
