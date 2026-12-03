# How the run worked: Q64_21_64_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_21_64_060

Page: cote 64, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:22 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=29
2026-12-03 15:18:02 UTC  CROP  P02 P02_c01.jpg scan_box=1025,61,1476,148 size=700x135
2026-12-03 15:18:02 UTC  CROP  P03 P03_c01.jpg scan_box=557,172,811,256 size=700x231
2026-12-03 15:18:02 UTC  CROP  P04 P04_c01.jpg scan_box=282,259,778,330 size=700x100
2026-12-03 15:18:03 UTC  CROP  P08 P08_c01.jpg scan_box=1464,421,1669,582 size=700x550
2026-12-03 15:18:03 UTC  CROP  P10 P10_c01.jpg scan_box=721,752,1006,867 size=700x282
2026-12-03 15:18:03 UTC  CROP  P13 P13_c01.jpg scan_box=579,986,650,1080 size=529x700
2026-12-03 15:18:04 UTC  CROP  P16 P16_c01.jpg scan_box=1321,1051,1496,1125 size=700x296
2026-12-03 15:18:04 UTC  CROP  P17 P17_c01.jpg scan_box=1275,1116,1667,1270 size=700x275
2026-12-03 15:18:04 UTC  CROP  P19 P19_c01.jpg scan_box=1393,1247,1501,1352 size=700x681
2026-12-03 15:18:05 UTC  CROP  P20 P20_c01.jpg scan_box=966,1397,1277,1501 size=700x234
2026-12-03 15:18:05 UTC  CROP  P21 P21_c01.jpg scan_box=1144,1491,1267,1604 size=700x643
2026-12-03 15:18:05 UTC  CROP  P23 P23_c01.jpg scan_box=510,2065,711,2150 size=700x296
2026-12-03 15:18:05 UTC  CROP  P24 P24_c01.jpg scan_box=228,2155,430,2275 size=700x416
2026-12-03 15:18:06 UTC  CROP  P25 P25_c01.jpg scan_box=403,2149,555,2245 size=700x442
2026-12-03 15:18:06 UTC  CROP  P26 P26_c01.jpg scan_box=797,2112,964,2238 size=700x528
2026-12-03 15:18:06 UTC  CROP  P27 P27_c01.jpg scan_box=272,2243,415,2343 size=700x490
2026-12-03 15:18:06 UTC  CROP  P28 P28_c01.jpg scan_box=669,2218,870,2331 size=700x394
2026-12-03 15:18:07 UTC  CROP  P29 P29_c01.jpg scan_box=1403,2183,1658,2305 size=700x335
2026-12-03 15:20:17 UTC  CROP  P24 P24_c02.jpg scan_box=350,2162,428,2247 size=642x700
2026-12-03 15:20:17 UTC  CROP  P17 P17_c02.jpg scan_box=241,1299,526,1473 size=700x427 on=G03
2026-12-03 15:21:00 UTC  READINGS  places=19 letters=38 seen_sha256=002a017f14f8b3534d8abe2b28fe0926db3fd1b05d3d5b0890eef6b4408b0834
2026-12-03 15:23:41 UTC  CROP  X01 X01_c01.jpg scan_box=1410,479,1632,597 size=700x372 on=G01
2026-12-03 15:24:58 UTC  APPLY  places=19 changed=11 page_sha256=509ba3d3141f0657de0ac9a29a6247f028c30edb3cd436a76e4f2ddc851add44 answers_sha256=a0fbccd24bc1f672f9810942ea965677f9baf005790e7fa0cca9df6eac2fa8fd unknown_commands=0
2026-12-03 15:24:58 UTC  DONE  all conditions hold
2026-12-03 15:25:45 UTC  DONE  all conditions hold
```
