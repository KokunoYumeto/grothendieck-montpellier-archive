# How the run worked: Q157x4_13_157-4_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_13_157-4_063

Page: cote 157-4, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 15:40:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:57 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=19
2026-12-03 15:36:49 UTC  CROP  P02 P02_c01.jpg scan_box=348,268,478,361 size=700x501
2026-12-03 15:36:50 UTC  CROP  P02 P02_c02.jpg scan_box=525,245,815,356 size=700x268
2026-12-03 15:36:51 UTC  CROP  P02 P02_c03.jpg scan_box=820,235,1293,352 size=700x173
2026-12-03 15:36:51 UTC  CROP  P08 P08_c01.jpg scan_box=506,719,676,810 size=700x375
2026-12-03 15:36:52 UTC  CROP  P09 P09_c01.jpg scan_box=1195,624,1621,737 size=700x186
2026-12-03 15:36:52 UTC  CROP  P11 P11_c01.jpg scan_box=1338,1034,1623,1128 size=700x231
2026-12-03 15:36:53 UTC  CROP  P12 P12_c01.jpg scan_box=165,1447,292,1549 size=700x562
2026-12-03 15:36:53 UTC  CROP  P15 P15_c01.jpg scan_box=180,1979,347,2055 size=700x319
2026-12-03 15:36:54 UTC  CROP  P18 P18_c01.jpg scan_box=984,2077,1102,2156 size=700x469
2026-12-03 15:37:50 UTC  READINGS  places=7 letters=7 seen_sha256=f0f52b3b2e0b5de0b7afcc3bbdbb07d952f3ac4b21400538c76e11c953fbb24f
2026-12-03 15:38:52 UTC  CROP  P09 P09_c02.jpg scan_box=1514,620,1605,741 size=526x700
2026-12-03 15:38:53 UTC  CROP  P12 P12_c02.jpg scan_box=167,1368,785,1568 size=700x227
2026-12-03 15:38:53 UTC  CROP  X01 X01_c01.jpg scan_box=810,581,965,655 size=700x334 on=G02
2026-12-03 15:40:19 UTC  APPLY  places=7 changed=7 page_sha256=30d862c415ad8d69782f8cf60ecf40c8015a91dec4d417acfd73eb40379b3395 answers_sha256=6091f44345bc948d9d82f163ee8e991d4bc1ba6cacc34cf1218f750658b06d51 unknown_commands=0
2026-12-03 15:40:19 UTC  DONE  all conditions hold
```
