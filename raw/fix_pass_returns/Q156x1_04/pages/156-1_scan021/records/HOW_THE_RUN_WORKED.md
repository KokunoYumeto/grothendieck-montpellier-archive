# How the run worked: Q156x1_04_156-1_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_04_156-1_021

Page: cote 156-1, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| PLAIN | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:54 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=10
2026-12-03 15:19:22 UTC  CROP  P01 P01_c01.jpg scan_box=406,63,809,347 size=700x493 on=page.jpg
2026-12-03 15:19:22 UTC  CROP  P01 P01_c02.jpg scan_box=438,59,638,207 size=700x518 on=page.jpg
2026-12-03 15:19:22 UTC  CROP  P02 P02_c01.jpg scan_box=1090,369,1170,448 size=700x691
2026-12-03 15:19:22 UTC  CROP  P03 P03_c01.jpg scan_box=273,492,569,585 size=700x220
2026-12-03 15:19:23 UTC  CROP  P04 P04_c01.jpg scan_box=517,770,746,947 size=700x541 on=G02
2026-12-03 15:19:23 UTC  CROP  P05 P05_c01.jpg scan_box=709,1006,946,1140 size=700x396 on=G02
2026-12-03 15:19:23 UTC  CROP  P06 P06_c01.jpg scan_box=543,839,726,953 size=700x436 on=G02
2026-12-03 15:19:23 UTC  CROP  P07 P07_c01.jpg scan_box=562,1011,945,1193 size=700x333 on=G02
2026-12-03 15:19:24 UTC  CROP  P08 P08_c01.jpg scan_box=300,1305,702,1382 size=700x134
2026-12-03 15:19:24 UTC  CROP  P09 P09_c01.jpg scan_box=649,1368,789,1443 size=700x375
2026-12-03 15:19:24 UTC  CROP  P10 P10_c01.jpg scan_box=512,1684,607,1765 size=700x597
2026-12-03 15:19:24 UTC  CROP  P11 P11_c01.jpg scan_box=960,1674,1046,1756 size=700x667
2026-12-03 15:19:25 UTC  CROP  P12 P12_c01.jpg scan_box=1116,1654,1366,1761 size=700x300
2026-12-03 15:19:25 UTC  CROP  P12 P12_c02.jpg scan_box=1367,1635,1608,1748 size=700x328
2026-12-03 15:19:25 UTC  CROP  P13 P13_c01.jpg scan_box=857,1876,1185,2005 size=700x275
2026-12-03 15:19:25 UTC  CROP  P14 P14_c01.jpg scan_box=1358,2180,1564,2265 size=700x289
2026-12-03 15:21:00 UTC  READINGS  places=14 letters=27 seen_sha256=8d9e5ff16fa9f61a20b3ab5db7f0f14843472668391e0c832481c6694241710a
2026-12-03 15:23:20 UTC  CROP  P13 P13_c02.jpg scan_box=1011,1887,1170,1962 size=700x330
2026-12-03 15:23:20 UTC  CROP  X01 X01_c01.jpg scan_box=511,768,743,946 size=700x537 on=G02
2026-12-03 15:23:37 UTC  CROP  X02 X02_c01.jpg scan_box=1002,1464,1142,1543 size=700x395 on=G03
2026-12-03 15:25:46 UTC  APPLY  places=14 changed=9 page_sha256=ac4b739444fbdd301418968eb8bd16359c56c5c410dbd27e06a3273922f9fabb answers_sha256=6a35b66c65a76c6fa05b4cc830587cce12a96135c78601aa815cba17279ba937 unknown_commands=0
2026-12-03 15:25:47 UTC  DONE  all conditions hold
2026-12-03 15:26:23 UTC  DONE  all conditions hold
```
