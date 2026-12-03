# How the run worked: Q157x3_66_157-3_329

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_66_157-3_329

Page: cote 157-3, scan 329. Written by tools/done.py from out/progress.log, 2026-12-03 17:17:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:01:57 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=20
2026-12-03 17:02:51 UTC  CROP  P01 P01_c01.jpg scan_box=832,18,911,76 size=700x514
2026-12-03 17:02:51 UTC  CROP  P02 P02_c01.jpg scan_box=1278,110,1383,169 size=700x393
2026-12-03 17:02:52 UTC  CROP  P03 P03_c01.jpg scan_box=888,174,971,236 size=700x523
2026-12-03 17:02:52 UTC  CROP  P04 P04_c01.jpg scan_box=1132,166,1245,235 size=700x427
2026-12-03 17:02:52 UTC  CROP  P06 P06_c01.jpg scan_box=472,297,576,360 size=700x424
2026-12-03 17:02:53 UTC  CROP  P10 P10_c01.jpg scan_box=1289,861,1380,944 size=700x638
2026-12-03 17:02:53 UTC  CROP  P14 P14_c01.jpg scan_box=234,1287,436,1370 size=700x288
2026-12-03 17:02:53 UTC  CROP  P18 P18_c01.jpg scan_box=522,2264,709,2337 size=700x273
2026-12-03 17:02:53 UTC  CROP  P19 P19_c01.jpg scan_box=1035,2220,1313,2321 size=700x254
2026-12-03 17:02:54 UTC  CROP  P20 P20_c01.jpg scan_box=1439,2210,1674,2334 size=700x369
2026-12-03 17:02:54 UTC  CROP  X01 X01_c01.jpg scan_box=873,1356,1125,1437 size=700x225 on=G03
2026-12-03 17:03:55 UTC  READINGS  places=10 letters=10 seen_sha256=99ea78dd873d2f7fc27930a0dad909b0ac929323dbcd3c6621f44376189c47ac
2026-12-03 17:05:00 UTC  CROP  P11 P11_c01.jpg scan_box=547,966,1073,1079 size=700x150
2026-12-03 17:05:58 UTC  APPLY  places=10 changed=9 page_sha256=fe411c77f81e0f267b1ad83ff637bc6d7e2d57c195d4854d50e044c196c2ecc6 answers_sha256=7534fc9f6ecb42912e424ffb2fc489685154558450d7b60d9ba01ac109e1d1d7 unknown_commands=0
2026-12-03 17:05:58 UTC  DONE  all conditions hold
2026-12-03 17:17:46 UTC  DONE  all conditions hold
```
