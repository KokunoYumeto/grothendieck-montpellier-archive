# How the run worked: Q157x2_15_157-2_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_15_157-2_076

Page: cote 157-2, scan 76. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:51 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=17
2026-12-03 15:53:53 UTC  CROP  P02 P02_c01.jpg scan_box=437,210,624,303 size=700x348
2026-12-03 15:53:54 UTC  CROP  P04 P04_c01.jpg scan_box=1152,290,1273,377 size=700x503
2026-12-03 15:53:54 UTC  CROP  P06 P06_c01.jpg scan_box=448,595,1019,725 size=700x159
2026-12-03 15:53:54 UTC  CROP  P07 P07_c01.jpg scan_box=1184,797,1448,885 size=700x233
2026-12-03 15:53:54 UTC  CROP  P08 P08_c01.jpg scan_box=319,944,539,1037 size=700x296
2026-12-03 15:53:54 UTC  CROP  P09 P09_c01.jpg scan_box=726,915,904,996 size=700x319
2026-12-03 15:53:55 UTC  CROP  P11 P11_c01.jpg scan_box=645,1325,879,1439 size=700x341
2026-12-03 15:53:55 UTC  CROP  P12 P12_c01.jpg scan_box=562,1432,669,1519 size=700x569
2026-12-03 15:53:55 UTC  CROP  P13 P13_c01.jpg scan_box=612,1515,1042,1625 size=700x179
2026-12-03 15:53:55 UTC  CROP  P13 P13_c02.jpg scan_box=1270,1499,1650,1603 size=700x192
2026-12-03 15:53:55 UTC  CROP  P14 P14_c01.jpg scan_box=235,1852,405,1906 size=700x222
2026-12-03 15:53:56 UTC  CROP  P15 P15_c01.jpg scan_box=241,1929,546,2040 size=700x255
2026-12-03 15:53:56 UTC  CROP  P18 P18_c01.jpg scan_box=12,1040,236,1269 size=685x700 on=G03
2026-12-03 15:55:30 UTC  READINGS  places=12 letters=12 seen_sha256=626df52c7287b5cddc9cb262e49348b6ee52392da817ded48252f059487402d8
2026-12-03 15:56:11 UTC  CROP  P13 P13_c03.jpg scan_box=422,1535,485,1601 size=668x700
2026-12-03 15:56:11 UTC  CROP  X01 X01_c01.jpg scan_box=1367,2211,1560,2301 size=700x326 on=G06
2026-12-03 15:56:11 UTC  CROP  P05 P05_c01.jpg scan_box=812,448,1204,565 size=700x209 on=G02
2026-12-03 15:58:52 UTC  APPLY  places=12 changed=10 page_sha256=92c33cf8a011b1832e5cacba639202a439b32f8711123c8a13a04b169fa40b3b answers_sha256=6c851b49cb1943608eb0f068d6cf424818fa29918dbde66214830b2dce4dd2a4 unknown_commands=1
2026-12-03 15:58:52 UTC  DONE  all conditions hold
```
