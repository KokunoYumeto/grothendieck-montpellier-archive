# How the run worked: Q45_05_45_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_05_45_026

Page: cote 45, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:11 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=12
2026-12-03 15:32:59 UTC  CROP  P01 P01_c01.jpg scan_box=711,73,917,152 size=700x268
2026-12-03 15:32:59 UTC  CROP  P02 P02_c01.jpg scan_box=928,151,1125,253 size=700x362
2026-12-03 15:32:59 UTC  CROP  P03 P03_c01.jpg scan_box=601,246,885,363 size=700x288
2026-12-03 15:33:00 UTC  CROP  P04 P04_c01.jpg scan_box=608,335,1019,478 size=700x244
2026-12-03 15:33:00 UTC  CROP  P04 P04_c02.jpg scan_box=627,467,1210,568 size=700x121
2026-12-03 15:33:00 UTC  CROP  P05 P05_c01.jpg scan_box=334,531,430,611 size=700x583
2026-12-03 15:33:01 UTC  CROP  P06 P06_c01.jpg scan_box=515,694,810,822 size=700x304
2026-12-03 15:33:01 UTC  CROP  P06 P06_c02.jpg scan_box=1166,693,1461,835 size=700x337
2026-12-03 15:33:01 UTC  CROP  P07 P07_c01.jpg scan_box=853,1043,936,1119 size=700x641
2026-12-03 15:33:02 UTC  CROP  P08 P08_c01.jpg scan_box=939,1036,1136,1125 size=700x316
2026-12-03 15:33:02 UTC  CROP  P09 P09_c01.jpg scan_box=400,1129,505,1210 size=700x540
2026-12-03 15:33:02 UTC  CROP  P10 P10_c01.jpg scan_box=1133,1118,1220,1209 size=669x700
2026-12-03 15:33:02 UTC  CROP  P11 P11_c01.jpg scan_box=1384,1112,1569,1206 size=700x356
2026-12-03 15:33:03 UTC  CROP  P12 P12_c01.jpg scan_box=305,1234,713,1326 size=700x158
2026-12-03 15:34:35 UTC  CROP  P04 P04_c03.jpg scan_box=1413,446,1657,598 size=700x436 on=G01
2026-12-03 15:34:35 UTC  CROP  P06 P06_c03.jpg scan_box=709,822,990,952 size=700x324 on=G02
2026-12-03 15:34:36 UTC  CROP  P06 P06_c04.jpg scan_box=1355,829,1631,916 size=700x221 on=G02
2026-12-03 15:35:19 UTC  READINGS  places=12 letters=20 seen_sha256=264a83a5095cd53ff3469ed164579f0d3ff0856921d6bc9e31eba34c757a8e21
2026-12-03 15:37:45 UTC  APPLY  places=12 changed=10 page_sha256=08cc2075a031808040c3c53b0bc46635a91f2a4179fe2cecf23e855dfaef0633 answers_sha256=841bf04839dcd2e93a08bcd13a37aa2775d5785822a6de4ed9135562198ee5cf unknown_commands=0
2026-12-03 15:37:45 UTC  DONE  all conditions hold
```
