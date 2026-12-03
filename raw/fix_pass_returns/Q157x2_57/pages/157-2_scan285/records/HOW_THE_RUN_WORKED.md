# How the run worked: Q157x2_57_157-2_285

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_57_157-2_285

Page: cote 157-2, scan 285. Written by tools/done.py from out/progress.log, 2026-12-03 20:46:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P17 (none (G03 x0.86)).

## The log

```
2026-12-03 20:41:53 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=23
2026-12-03 20:42:01 UTC  CROP  P05 P05_c01.jpg scan_box=901,283,1068,376 size=700x390
2026-12-03 20:42:01 UTC  CROP  P08 P08_c01.jpg scan_box=1472,287,1609,365 size=700x399
2026-12-03 20:42:02 UTC  CROP  P10 P10_c01.jpg scan_box=1299,362,1409,424 size=700x395
2026-12-03 20:42:02 UTC  CROP  P13 P13_c01.jpg scan_box=251,772,596,893 size=700x246
2026-12-03 20:42:02 UTC  CROP  P13 P13_c02.jpg scan_box=709,751,886,874 size=700x486
2026-12-03 20:42:02 UTC  CROP  P13 P13_c03.jpg scan_box=1036,753,1288,888 size=700x375
2026-12-03 20:42:02 UTC  CROP  P14 P14_c01.jpg scan_box=251,978,545,1096 size=700x281
2026-12-03 20:42:02 UTC  CROP  P14 P14_c02.jpg scan_box=724,924,925,1062 size=700x481
2026-12-03 20:42:02 UTC  CROP  P14 P14_c03.jpg scan_box=1075,932,1303,1076 size=700x442
2026-12-03 20:42:02 UTC  CROP  P16 P16_c01.jpg scan_box=1010,1479,1420,1641 size=700x277
2026-12-03 20:42:02 UTC  CROP  P16 P16_c02.jpg scan_box=943,1629,1599,1762 size=700x142
2026-12-03 20:42:02 UTC  CROP  P18 P18_c01.jpg scan_box=794,1782,920,1861 size=700x439
2026-12-03 20:42:02 UTC  CROP  P22 P22_c01.jpg scan_box=674,2030,850,2106 size=700x302
2026-12-03 20:42:02 UTC  CROP  P24 P24_c01.jpg scan_box=11,1561,609,2115 size=700x648 on=page.jpg
2026-12-03 20:42:27 UTC  READINGS  places=10 letters=10 seen_sha256=835bad94adb47ee83617b214400265679555714c2ed49135a9a96d985ccc8f4d
2026-12-03 20:43:08 UTC  APPLY  places=10 changed=7 page_sha256=1bb6c93e31c8e5d9600ea5d8e5499f3b9ac3341282a03048508eaaad32f6ab11 answers_sha256=7cf818a1ec3618f0c706ca588fbbd50481fb6b2d3fbb2459505610d7aef18420 unknown_commands=0
2026-12-03 20:43:08 UTC  DONE  all conditions hold
2026-12-03 20:46:38 UTC  DONE  all conditions hold
```
