# How the run worked: Q157x1_53_157-1_268

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_53_157-1_268

Page: cote 157-1, scan 268. Written by tools/done.py from out/progress.log, 2026-12-03 18:50:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:39:51 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=14
2026-12-03 18:40:30 UTC  CROP  P01 P01_c01.jpg scan_box=563,62,978,174 size=700x189
2026-12-03 18:40:30 UTC  CROP  P02 P02_c01.jpg scan_box=1192,190,1308,280 size=700x543
2026-12-03 18:40:31 UTC  CROP  P06 P06_c01.jpg scan_box=792,753,1257,906 size=700x230
2026-12-03 18:40:31 UTC  CROP  P06 P06_c02.jpg scan_box=1361,654,1666,918 size=700x606
2026-12-03 18:40:31 UTC  CROP  P07 P07_c01.jpg scan_box=493,941,635,1005 size=700x315
2026-12-03 18:40:31 UTC  CROP  P08 P08_c01.jpg scan_box=620,944,1055,1179 size=700x378
2026-12-03 18:40:31 UTC  CROP  P09 P09_c01.jpg scan_box=932,1191,1320,1387 size=700x354
2026-12-03 18:40:31 UTC  CROP  P09 P09_c02.jpg scan_box=1246,1159,1667,1268 size=700x181
2026-12-03 18:40:32 UTC  CROP  P09 P09_c03.jpg scan_box=1358,1252,1667,1454 size=700x458
2026-12-03 18:40:32 UTC  CROP  P10 P10_c01.jpg scan_box=804,1447,1200,1574 size=700x224
2026-12-03 18:40:32 UTC  CROP  P11 P11_c01.jpg scan_box=513,1750,1025,1929 size=700x245
2026-12-03 18:40:32 UTC  CROP  P14 P14_c01.jpg scan_box=671,2046,976,2201 size=700x356
2026-12-03 18:40:32 UTC  CROP  P14 P14_c02.jpg scan_box=988,1990,1336,2147 size=700x316
2026-12-03 18:40:33 UTC  CROP  P14 P14_c03.jpg scan_box=669,2170,1081,2292 size=700x207
2026-12-03 18:41:33 UTC  READINGS  places=9 letters=9 seen_sha256=4a88662fcfe137847b1f8d357b228fd66d4064f55a028a9596bbeb0a9fc40987
2026-12-03 18:42:48 UTC  CROP  X01 X01_c01.jpg scan_box=1300,1888,1490,2040 size=700x560 on=G04
2026-12-03 18:42:48 UTC  CROP  X02 X02_c01.jpg scan_box=372,615,565,703 size=700x319 on=G02
2026-12-03 18:44:45 UTC  APPLY  places=9 changed=6 page_sha256=31106c0ab4af0307a015136748c7c4592dfbe21c832115e43845c0a4aa1a8fdb answers_sha256=c4a5b2a3d7c5d929765dd63a31dd3c18277fbc6919970b4c24acec8fe9776df4 unknown_commands=0
2026-12-03 18:44:45 UTC  DONE  all conditions hold
2026-12-03 18:50:32 UTC  DONE  all conditions hold
```
