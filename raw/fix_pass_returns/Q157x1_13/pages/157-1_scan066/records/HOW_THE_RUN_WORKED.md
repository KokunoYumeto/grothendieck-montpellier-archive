# How the run worked: Q157x1_13_157-1_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_13_157-1_066

Page: cote 157-1, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:05 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=13
2026-12-03 15:54:16 UTC  CROP  P03 P03_c01.jpg scan_box=1203,705,1325,834 size=662x700
2026-12-03 15:54:16 UTC  CROP  P04 P04_c01.jpg scan_box=753,925,938,1024 size=700x375
2026-12-03 15:54:17 UTC  CROP  P05 P05_c01.jpg scan_box=1388,896,1600,1002 size=700x350
2026-12-03 15:54:18 UTC  CROP  P07 P07_c01.jpg scan_box=512,1430,636,1519 size=700x502
2026-12-03 15:54:18 UTC  CROP  P08 P08_c01.jpg scan_box=951,1398,1048,1483 size=700x613
2026-12-03 15:54:19 UTC  CROP  P09 P09_c01.jpg scan_box=220,1532,381,1613 size=700x352
2026-12-03 15:54:19 UTC  CROP  P10 P10_c01.jpg scan_box=971,1671,1060,1767 size=649x700
2026-12-03 15:54:20 UTC  CROP  P11 P11_c01.jpg scan_box=609,1866,744,1926 size=700x311
2026-12-03 15:54:20 UTC  CROP  P12 P12_c01.jpg scan_box=333,2199,425,2255 size=700x426
2026-12-03 15:55:38 UTC  CROP  P10 P10_c02.jpg scan_box=381,1684,769,1856 size=700x310
2026-12-03 15:55:39 UTC  CROP  P10 P10_c03.jpg scan_box=1027,1670,1483,1831 size=700x247
2026-12-03 15:56:17 UTC  READINGS  places=9 letters=9 seen_sha256=5adf56f9f3db1669d1151cb4993ac386f89d467298a6595bd877e052a0e4f457
2026-12-03 15:57:51 UTC  CROP  X01 X01_c01.jpg scan_box=370,2039,541,2112 size=700x299 on=G04
2026-12-03 15:57:52 UTC  CROP  X02 X02_c01.jpg scan_box=545,2098,720,2181 size=700x332 on=G05
2026-12-03 16:01:04 UTC  APPLY  places=9 changed=11 page_sha256=2e0407c9bee81d45ebfaf261027fca9163ee15a09bcd2ff4fcc098bab4ab363f answers_sha256=ad69c0ae8c309c2d837e7efc65cdd61eba21d7815f6415b8ce373337aec9bb7d unknown_commands=0
2026-12-03 16:01:04 UTC  DONE  all conditions hold
2026-12-03 16:07:22 UTC  DONE  all conditions hold
```
