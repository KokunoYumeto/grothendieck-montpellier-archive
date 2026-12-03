# How the run worked: Q84_09_84_172

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_09_84_172

Page: cote 84, scan 172. Written by tools/done.py from out/progress.log, 2026-12-03 09:06:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:51:22 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=8
2026-12-03 08:52:17 UTC  CROP  P01 P01_c01.jpg scan_box=297,24,447,114 size=700x420
2026-12-03 08:52:18 UTC  CROP  P02 P02_c01.jpg scan_box=957,215,1375,315 size=700x167
2026-12-03 08:52:18 UTC  CROP  P02 P02_c02.jpg scan_box=1123,306,1462,456 size=700x310
2026-12-03 08:52:18 UTC  CROP  P03 P03_c01.jpg scan_box=526,486,592,549 size=700x668
2026-12-03 08:52:18 UTC  CROP  P03 P03_c02.jpg scan_box=316,573,722,758 size=700x319
2026-12-03 08:52:18 UTC  CROP  P03 P03_c03.jpg scan_box=693,965,832,1087 size=700x614
2026-12-03 08:52:18 UTC  CROP  P04 P04_c01.jpg scan_box=407,1246,789,1380 size=700x246
2026-12-03 08:52:18 UTC  CROP  P04 P04_c02.jpg scan_box=801,1231,1518,1393 size=700x158
2026-12-03 08:52:19 UTC  CROP  P05 P05_c01.jpg scan_box=402,1362,735,1466 size=700x219
2026-12-03 08:52:19 UTC  CROP  P06 P06_c01.jpg scan_box=271,1460,663,1608 size=700x264
2026-12-03 08:52:19 UTC  CROP  P06 P06_c02.jpg scan_box=583,1745,1019,1834 size=700x143
2026-12-03 08:52:19 UTC  CROP  P07 P07_c01.jpg scan_box=455,2062,970,2269 size=700x281
2026-12-03 08:52:19 UTC  CROP  P08 P08_c01.jpg scan_box=1136,2116,1411,2274 size=700x402
2026-12-03 08:52:19 UTC  CROP  P08 P08_c02.jpg scan_box=1241,2254,1521,2350 size=700x240
2026-12-03 08:52:20 UTC  CROP  P09 P09_c01.jpg scan_box=1253,102,1675,196 size=700x156 on=G02
2026-12-03 08:52:20 UTC  CROP  P10 P10_c01.jpg scan_box=1194,1571,1627,1775 size=700x330 on=G05
2026-12-03 08:54:09 UTC  READINGS  places=10 letters=18 seen_sha256=5ac031248762fd94779b400c0f2f64f83cef4ff8b100a4fe9b5447828931ef56
2026-12-03 08:55:17 UTC  CROP  P02 P02_c03.jpg scan_box=923,124,1225,183 size=700x137
2026-12-03 08:55:17 UTC  CROP  P06 P06_c03.jpg scan_box=867,1484,1031,1568 size=700x359
2026-12-03 08:58:57 UTC  APPLY  places=10 changed=10 page_sha256=991472026c9a52b0f4d1a430f4d8060f9799095395f671d335632a2b25776cab answers_sha256=79f9df432903a039ff4c72df1a64718a0852980671e4d644746b70b498b5eaad unknown_commands=0
2026-12-03 08:58:57 UTC  DONE  all conditions hold
2026-12-03 09:03:21 UTC  DONE  all conditions hold
2026-12-03 09:06:06 UTC  DONE  all conditions hold
```
