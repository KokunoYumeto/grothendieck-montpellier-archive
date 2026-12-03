# How the run worked: Q157x5_07_157-5_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_07_157-5_036

Page: cote 157-5, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:43 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=14
2026-12-03 15:34:39 UTC  CROP  P01 P01_c01.jpg scan_box=217,95,454,202 size=700x316
2026-12-03 15:34:40 UTC  CROP  P02 P02_c01.jpg scan_box=1411,174,1613,262 size=700x305
2026-12-03 15:34:42 UTC  CROP  P03 P03_c01.jpg scan_box=1230,367,1522,453 size=700x206
2026-12-03 15:34:42 UTC  CROP  P04 P04_c01.jpg scan_box=974,638,1213,719 size=700x237
2026-12-03 15:34:43 UTC  CROP  P05 P05_c01.jpg scan_box=1393,626,1602,716 size=700x301
2026-12-03 15:34:44 UTC  CROP  P06 P06_c01.jpg scan_box=247,943,355,1044 size=700x655
2026-12-03 15:34:45 UTC  CROP  P12 P12_c01.jpg scan_box=893,1902,1001,1995 size=700x603
2026-12-03 15:34:46 UTC  CROP  P13 P13_c01.jpg scan_box=722,1974,937,2070 size=700x313
2026-12-03 15:34:46 UTC  CROP  P13 P13_c02.jpg scan_box=1378,1941,1636,2037 size=700x260
2026-12-03 15:34:47 UTC  CROP  P13 P13_c03.jpg scan_box=712,2059,1057,2146 size=700x177
2026-12-03 15:34:47 UTC  CROP  P14 P14_c01.jpg scan_box=1155,2101,1262,2203 size=700x667
2026-12-03 15:36:16 UTC  READINGS  places=9 letters=9 seen_sha256=57c82d97a884149c0077f77ac3e9c2f5e029a3a06a9c3ac02ba41051ce8aa930
2026-12-03 15:37:00 UTC  CROP  X01 X01_c01.jpg scan_box=1099,1268,1231,1384 size=700x615 on=G03
2026-12-03 15:38:03 UTC  APPLY  places=9 changed=8 page_sha256=b64740457c0d97676a40eee6f9acfb34446d236892e5e8fd04ec1ebf3f6c1a35 answers_sha256=f628a7d5cfae1b58cc72532b7c8abde4ae3f4f66f10660de0712a5d0af40dcd5 unknown_commands=0
2026-12-03 15:38:03 UTC  DONE  all conditions hold
2026-12-03 15:58:54 UTC  DONE  all conditions hold
```
