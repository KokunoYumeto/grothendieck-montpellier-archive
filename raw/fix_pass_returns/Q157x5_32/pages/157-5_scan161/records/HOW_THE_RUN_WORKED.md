# How the run worked: Q157x5_32_157-5_161

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_32_157-5_161

Page: cote 157-5, scan 161. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:56 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=28
2026-12-03 15:33:34 UTC  CROP  P01 P01_c01.jpg scan_box=535,82,585,156 size=473x700
2026-12-03 15:33:35 UTC  CROP  P04 P04_c01.jpg scan_box=1367,335,1409,403 size=432x700
2026-12-03 15:33:35 UTC  CROP  P05 P05_c01.jpg scan_box=1438,332,1500,398 size=658x700
2026-12-03 15:33:36 UTC  CROP  P07 P07_c01.jpg scan_box=178,465,360,532 size=700x258
2026-12-03 15:33:37 UTC  CROP  P11 P11_c01.jpg scan_box=800,553,949,631 size=700x366
2026-12-03 15:33:37 UTC  CROP  P13 P13_c01.jpg scan_box=931,696,1039,784 size=700x570
2026-12-03 15:33:38 UTC  CROP  P15 P15_c01.jpg scan_box=888,809,1192,897 size=700x203
2026-12-03 15:33:38 UTC  CROP  P16 P16_c01.jpg scan_box=562,1054,645,1165 size=523x700
2026-12-03 15:33:39 UTC  CROP  P17 P17_c01.jpg scan_box=816,1032,936,1131 size=700x578
2026-12-03 15:33:40 UTC  CROP  P18 P18_c01.jpg scan_box=1027,952,1157,1058 size=700x571
2026-12-03 15:33:41 UTC  CROP  P22 P22_c01.jpg scan_box=982,1370,1251,1466 size=700x250
2026-12-03 15:33:41 UTC  CROP  P23 P23_c01.jpg scan_box=1230,1432,1446,1524 size=700x298
2026-12-03 15:33:42 UTC  CROP  P24 P24_c01.jpg scan_box=267,1641,566,1784 size=700x335
2026-12-03 15:33:43 UTC  CROP  P25 P25_c01.jpg scan_box=882,1544,1008,1660 size=700x644
2026-12-03 15:33:44 UTC  CROP  P26 P26_c01.jpg scan_box=276,1795,814,1962 size=700x217
2026-12-03 15:33:44 UTC  CROP  P27 P27_c01.jpg scan_box=526,1922,704,2012 size=700x354
2026-12-03 15:33:45 UTC  CROP  P27 P27_c02.jpg scan_box=1069,1839,1299,1964 size=700x380
2026-12-03 15:33:46 UTC  CROP  P27 P27_c03.jpg scan_box=1295,1795,1448,1921 size=700x576
2026-12-03 15:33:47 UTC  CROP  P28 P28_c01.jpg scan_box=391,2011,827,2124 size=700x181
2026-12-03 15:35:24 UTC  READINGS  places=17 letters=17 seen_sha256=960da8acba612dd7d8184c9f2ff382d32ff411303656924dc84a1cb72ad92309
2026-12-03 15:36:16 UTC  CROP  P22 P22_c02.jpg scan_box=1185,1345,1353,1444 size=700x413
2026-12-03 15:36:17 UTC  CROP  X01 X01_c01.jpg scan_box=1031,1278,1500,1416 size=700x206 on=G02
2026-12-03 15:36:17 UTC  CROP  X02 X02_c01.jpg scan_box=430,1338,541,1442 size=700x656 on=G02
2026-12-03 15:38:28 UTC  APPLY  places=17 changed=14 page_sha256=c9caf41d5fdae3cbf1ca09bf70c0d32c9658d54207a7ff6b0bb840664de76142 answers_sha256=ef699b412868ab9327d91c39b3b9d4c084b958d3000f508b4a92e68353ba2f03 unknown_commands=0
2026-12-03 15:38:28 UTC  DONE  all conditions hold
2026-12-03 15:59:58 UTC  DONE  all conditions hold
```
