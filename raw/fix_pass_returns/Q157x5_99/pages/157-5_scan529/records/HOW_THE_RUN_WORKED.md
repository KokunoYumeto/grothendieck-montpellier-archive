# How the run worked: Q157x5_99_157-5_529

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_99_157-5_529

Page: cote 157-5, scan 529. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:05 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-03 15:57:39 UTC  CROP  P01 P01_c01.jpg scan_box=532,80,667,165 size=700x441
2026-12-03 15:57:40 UTC  CROP  P03 P03_c01.jpg scan_box=573,545,776,663 size=700x407
2026-12-03 15:57:40 UTC  CROP  P05 P05_c01.jpg scan_box=1027,1117,1266,1237 size=700x351
2026-12-03 15:57:40 UTC  CROP  P06 P06_c01.jpg scan_box=1042,1193,1302,1286 size=700x250
2026-12-03 15:57:40 UTC  CROP  P07 P07_c01.jpg scan_box=521,1372,736,1512 size=700x456
2026-12-03 15:57:41 UTC  CROP  P07 P07_c02.jpg scan_box=770,1312,1332,1457 size=700x181
2026-12-03 15:57:41 UTC  CROP  P08 P08_c01.jpg scan_box=891,1671,1062,1776 size=700x430 on=G04
2026-12-03 15:57:41 UTC  CROP  P10 P10_c01.jpg scan_box=1274,1686,1641,1849 size=700x311 on=G04
2026-12-03 15:57:41 UTC  CROP  P11 P11_c01.jpg scan_box=268,1935,473,2051 size=700x396
2026-12-03 15:57:42 UTC  CROP  P13 P13_c01.jpg scan_box=1406,2021,1608,2119 size=700x340
2026-12-03 15:57:42 UTC  CROP  P14 P14_c01.jpg scan_box=589,2215,750,2307 size=700x400
2026-12-03 15:57:42 UTC  CROP  P15 P15_c01.jpg scan_box=1400,2153,1669,2268 size=700x299
2026-12-03 15:59:27 UTC  READINGS  places=11 letters=11 seen_sha256=1c4c64595fc924f3d27ae7c71e3e01f53c9a4aa840386ba7943c97247be5693f
2026-12-03 16:01:21 UTC  CROP  P03 P03_c02.jpg scan_box=762,550,955,637 size=700x316
2026-12-03 16:01:21 UTC  CROP  P07 P07_c03.jpg scan_box=1150,1316,1337,1414 size=700x367
2026-12-03 16:03:43 UTC  APPLY  places=11 changed=8 page_sha256=cfd4e0ed7521b2bb1f9a56e2c567b871cfae51701ea056ab2c82f6878cf798a0 answers_sha256=e9e237063f3b8488d5742867f26e794688e48a0a2cd19c7456194fd728c76a17 unknown_commands=0
2026-12-03 16:03:43 UTC  DONE  all conditions hold
2026-12-03 16:04:13 UTC  DONE  all conditions hold
```
