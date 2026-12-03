# How the run worked: Q157x4_50_157-4_253

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_50_157-4_253

Page: cote 157-4, scan 253. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:21 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=27
2026-12-03 15:44:16 UTC  CROP  P01 P01_c01.jpg scan_box=619,94,878,209 size=700x311
2026-12-03 15:44:17 UTC  CROP  P03 P03_c01.jpg scan_box=1224,191,1423,261 size=700x246
2026-12-03 15:44:17 UTC  CROP  P04 P04_c01.jpg scan_box=745,246,846,351 size=673x700
2026-12-03 15:44:17 UTC  CROP  P07 P07_c01.jpg scan_box=519,577,666,664 size=700x414
2026-12-03 15:44:18 UTC  CROP  P09 P09_c01.jpg scan_box=1033,631,1173,705 size=700x370
2026-12-03 15:44:18 UTC  CROP  P16 P16_c01.jpg scan_box=346,1278,687,1386 size=700x222
2026-12-03 15:44:18 UTC  CROP  P20 P20_c01.jpg scan_box=904,1534,1251,1628 size=700x190
2026-12-03 15:44:18 UTC  CROP  P23 P23_c01.jpg scan_box=615,1833,1295,1961 size=700x132
2026-12-03 15:44:19 UTC  CROP  P25 P25_c01.jpg scan_box=764,1989,1145,2095 size=700x195
2026-12-03 15:44:19 UTC  CROP  P26 P26_c01.jpg scan_box=528,2096,892,2216 size=700x231
2026-12-03 15:44:19 UTC  CROP  P26 P26_c02.jpg scan_box=898,2054,1221,2194 size=700x303
2026-12-03 15:44:20 UTC  CROP  P22 P22_c01.jpg scan_box=1387,1695,1572,1808 size=700x428
2026-12-03 15:45:36 UTC  READINGS  places=10 letters=10 seen_sha256=10835172a5cd5719b951a3a683cf657653f43edf90833c63cb0ba16affc1424d
2026-12-03 15:47:23 UTC  CROP  X01 X01_c01.jpg scan_box=873,1446,1086,1542 size=700x315 on=G03
2026-12-03 15:47:23 UTC  CROP  X02 X02_c01.jpg scan_box=981,2191,1158,2268 size=700x305 on=G04
2026-12-03 15:48:41 UTC  APPLY  places=10 changed=10 page_sha256=0026bb226b142054a72b06b09c363e3cb52f16d6bf2d836418f4fdd66acfb571 answers_sha256=0aba515a8f92a7f4c5f52483ce9f29984a0aec318e67772ad47e8add5fb9b144 unknown_commands=0
2026-12-03 15:48:41 UTC  DONE  all conditions hold
2026-12-03 15:59:05 UTC  DONE  all conditions hold
```
