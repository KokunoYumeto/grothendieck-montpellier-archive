# How the run worked: Q157x1_39_157-1_198

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_39_157-1_198

Page: cote 157-1, scan 198. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: X02 (none (G04 x0.86)).

## The log

```
2026-12-03 15:41:50 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=27
2026-12-03 15:43:07 UTC  CROP  P02 P02_c01.jpg scan_box=1036,92,1181,167 size=700x362
2026-12-03 15:43:07 UTC  CROP  P03 P03_c01.jpg scan_box=271,215,401,316 size=700x544
2026-12-03 15:43:07 UTC  CROP  P03 P03_c02.jpg scan_box=1000,201,1230,329 size=700x390
2026-12-03 15:43:08 UTC  CROP  P07 P07_c01.jpg scan_box=1322,682,1645,785 size=700x223
2026-12-03 15:43:08 UTC  CROP  P10 P10_c01.jpg scan_box=1311,829,1667,966 size=700x269
2026-12-03 15:43:08 UTC  CROP  P11 P11_c01.jpg scan_box=389,991,766,1104 size=700x210
2026-12-03 15:43:08 UTC  CROP  P13 P13_c01.jpg scan_box=278,1294,395,1404 size=700x658
2026-12-03 15:43:09 UTC  CROP  P14 P14_c01.jpg scan_box=1202,1196,1504,1320 size=700x287
2026-12-03 15:43:09 UTC  CROP  P17 P17_c01.jpg scan_box=1024,1397,1234,1513 size=700x387
2026-12-03 15:43:09 UTC  CROP  P18 P18_c01.jpg scan_box=953,1518,1173,1607 size=700x283
2026-12-03 15:43:09 UTC  CROP  P20 P20_c01.jpg scan_box=640,1828,771,1914 size=700x460 on=G04
2026-12-03 15:43:10 UTC  CROP  P23 P23_c01.jpg scan_box=1223,2079,1438,2157 size=700x254
2026-12-03 15:43:10 UTC  CROP  P24 P24_c01.jpg scan_box=726,2199,887,2287 size=700x383
2026-12-03 15:43:10 UTC  CROP  P25 P25_c01.jpg scan_box=946,2191,1576,2279 size=700x98
2026-12-03 15:43:11 UTC  CROP  X01 X01_c01.jpg scan_box=1270,1280,1564,1379 size=700x236 on=G03
2026-12-03 15:44:34 UTC  READINGS  places=13 letters=13 seen_sha256=45ba42f18960a3b941d289839276240dbc663128b73f387d67e832b71ef62f34
2026-12-03 15:46:10 UTC  CROP  P03 P03_c03.jpg scan_box=704,217,827,327 size=700x626
2026-12-03 15:46:10 UTC  CROP  X02 X02_c01.jpg scan_box=1347,421,1507,494 size=700x319 on=G02
2026-12-03 15:51:17 UTC  APPLY  places=13 changed=11 page_sha256=dc70f9714311c916e3c1e9ebbd8d407b92fd5b976a453bc9d37b33adf7f6ee66 answers_sha256=b86d67642618dd970be33cb3430762fb7a44124d3ae57c64ea69f8782748a952 unknown_commands=0
2026-12-03 15:51:17 UTC  DONE  all conditions hold
2026-12-03 16:03:07 UTC  DONE  all conditions hold
2026-12-03 16:05:06 UTC  DONE  all conditions hold
```
