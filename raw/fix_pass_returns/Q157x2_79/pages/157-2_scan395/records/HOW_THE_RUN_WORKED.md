# How the run worked: Q157x2_79_157-2_395

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_79_157-2_395

Page: cote 157-2, scan 395. Written by tools/done.py from out/progress.log, 2026-12-03 16:58:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:53:35 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=31
2026-12-03 16:54:26 UTC  CROP  P02 P02_c01.jpg scan_box=1053,271,1238,348 size=700x291
2026-12-03 16:54:26 UTC  CROP  P02 P02_c02.jpg scan_box=1333,256,1499,350 size=700x396
2026-12-03 16:54:27 UTC  CROP  P03 P03_c01.jpg scan_box=1436,533,1569,615 size=700x432
2026-12-03 16:54:27 UTC  CROP  P07 P07_c01.jpg scan_box=1243,855,1386,939 size=700x411
2026-12-03 16:54:27 UTC  CROP  P10 P10_c01.jpg scan_box=1276,940,1535,1022 size=700x222
2026-12-03 16:54:27 UTC  CROP  P11 P11_c01.jpg scan_box=767,1067,954,1160 size=700x348
2026-12-03 16:54:27 UTC  CROP  P13 P13_c01.jpg scan_box=304,1154,542,1238 size=700x247
2026-12-03 16:54:28 UTC  CROP  P23 P23_c01.jpg scan_box=688,1982,1027,2120 size=700x285
2026-12-03 16:54:28 UTC  CROP  P25 P25_c01.jpg scan_box=327,2147,541,2233 size=700x281
2026-12-03 16:54:28 UTC  CROP  P26 P26_c01.jpg scan_box=1104,2065,1288,2156 size=700x346
2026-12-03 16:54:28 UTC  CROP  P28 P28_c01.jpg scan_box=727,2178,850,2271 size=700x529
2026-12-03 16:54:29 UTC  CROP  P30 P30_c01.jpg scan_box=327,2300,525,2349 size=700x173
2026-12-03 16:56:02 UTC  CROP  P04 P04_c01.jpg scan_box=734,674,882,770 size=700x454
2026-12-03 16:56:02 UTC  CROP  X01 X01_c01.jpg scan_box=1420,1936,1565,2045 size=700x526 on=G03
2026-12-03 16:56:46 UTC  READINGS  places=11 letters=11 seen_sha256=51f1600d4141f79d2fc80aa7967872e8fa3736410bb4a890eab29ae7115a7951
2026-12-03 16:58:49 UTC  APPLY  places=11 changed=9 page_sha256=37dbe0d115f4e83873eaa17eb6ebd231f90ecfacff40b5b24e3ce4da7773f481 answers_sha256=d42957eef0381da22028c443ebb93c42e2d39666a14811f9e57b0f1c7cb0b39a unknown_commands=0
2026-12-03 16:58:49 UTC  DONE  all conditions hold
```
