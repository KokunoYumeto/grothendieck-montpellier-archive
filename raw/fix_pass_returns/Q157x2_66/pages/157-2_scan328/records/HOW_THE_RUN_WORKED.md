# How the run worked: Q157x2_66_157-2_328

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_66_157-2_328

Page: cote 157-2, scan 328. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:22 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=23
2026-12-03 15:41:24 UTC  CROP  P01 P01_c01.jpg scan_box=551,112,679,182 size=700x383
2026-12-03 15:41:25 UTC  CROP  P02 P02_c01.jpg scan_box=247,221,484,284 size=700x186
2026-12-03 15:41:25 UTC  CROP  P03 P03_c01.jpg scan_box=677,195,824,280 size=700x405
2026-12-03 15:41:25 UTC  CROP  P05 P05_c01.jpg scan_box=1433,285,1542,397 size=681x700
2026-12-03 15:41:26 UTC  CROP  P07 P07_c01.jpg scan_box=1510,718,1559,786 size=504x700
2026-12-03 15:41:26 UTC  CROP  P09 P09_c01.jpg scan_box=321,959,400,1027 size=700x603
2026-12-03 15:41:26 UTC  CROP  P10 P10_c01.jpg scan_box=1349,1002,1497,1056 size=700x255
2026-12-03 15:41:26 UTC  CROP  P11 P11_c01.jpg scan_box=793,1123,896,1186 size=700x428
2026-12-03 15:41:26 UTC  CROP  P14 P14_c01.jpg scan_box=227,1231,427,1332 size=700x354
2026-12-03 15:41:27 UTC  CROP  P15 P15_c01.jpg scan_box=619,1237,738,1290 size=700x312
2026-12-03 15:41:27 UTC  CROP  P16 P16_c01.jpg scan_box=867,1237,996,1299 size=700x336
2026-12-03 15:41:27 UTC  CROP  P20 P20_c01.jpg scan_box=980,2001,1132,2103 size=700x470
2026-12-03 15:41:28 UTC  CROP  P22 P22_c01.jpg scan_box=1434,2096,1615,2164 size=700x263
2026-12-03 15:43:09 UTC  READINGS  places=13 letters=13 seen_sha256=b61f1bbc757f3d23283c76db24737e8482221a1700778ede1ff09275f4c1d839
2026-12-03 15:44:28 UTC  CROP  P02 P02_c02.jpg scan_box=1521,106,1640,203 size=700x571
2026-12-03 15:45:37 UTC  APPLY  places=13 changed=9 page_sha256=77986d364cf3272bb0a515b77f95b4511f58923740f8104af0fe442688b3a052 answers_sha256=476f1908be64c198dd8cda5360d3caf2c4a097d765e6382f0771ffd63cac8376 unknown_commands=0
2026-12-03 15:45:38 UTC  DONE  all conditions hold
2026-12-03 16:07:39 UTC  DONE  all conditions hold
```
