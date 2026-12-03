# How the run worked: Q157x1_20_157-1_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_20_157-1_100

Page: cote 157-1, scan 100. Written by tools/done.py from out/progress.log, 2026-12-03 16:30:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:19 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=18
2026-12-03 15:59:53 UTC  CROP  P01 P01_c01.jpg scan_box=821,105,933,182 size=700x481
2026-12-03 15:59:53 UTC  CROP  P02 P02_c01.jpg scan_box=1461,193,1586,260 size=700x375
2026-12-03 15:59:54 UTC  CROP  P03 P03_c01.jpg scan_box=377,296,675,369 size=700x171
2026-12-03 15:59:54 UTC  CROP  P04 P04_c01.jpg scan_box=535,498,658,567 size=700x393
2026-12-03 15:59:54 UTC  CROP  P08 P08_c01.jpg scan_box=729,847,1391,945 size=700x104
2026-12-03 15:59:54 UTC  CROP  P09 P09_c01.jpg scan_box=510,969,706,1046 size=700x275
2026-12-03 15:59:55 UTC  CROP  P10 P10_c01.jpg scan_box=1017,914,1184,984 size=700x293
2026-12-03 15:59:55 UTC  CROP  P11 P11_c01.jpg scan_box=668,1057,827,1142 size=700x374
2026-12-03 15:59:55 UTC  CROP  P11 P11_c02.jpg scan_box=1285,984,1672,1118 size=700x242
2026-12-03 15:59:55 UTC  CROP  P11 P11_c03.jpg scan_box=1175,1122,1442,1205 size=700x218
2026-12-03 15:59:55 UTC  CROP  P11 P11_c04.jpg scan_box=831,1308,1083,1440 size=700x367
2026-12-03 15:59:56 UTC  CROP  P12 P12_c01.jpg scan_box=1424,1354,1496,1474 size=420x700
2026-12-03 15:59:56 UTC  CROP  P13 P13_c01.jpg scan_box=1077,1498,1206,1570 size=700x391
2026-12-03 15:59:56 UTC  CROP  P14 P14_c01.jpg scan_box=858,1730,1110,1818 size=700x244
2026-12-03 15:59:56 UTC  CROP  P15 P15_c01.jpg scan_box=1456,1795,1614,1886 size=700x403
2026-12-03 15:59:57 UTC  CROP  P16 P16_c01.jpg scan_box=934,2095,1107,2184 size=700x360
2026-12-03 15:59:57 UTC  CROP  P19 P19_c01.jpg scan_box=47,43,156,140 size=700x623
2026-12-03 16:02:12 UTC  READINGS  places=14 letters=14 seen_sha256=22d5f095727dd053b830258320f199c06d53887b0948507dec1afc712f12fab7
2026-12-03 16:07:08 UTC  APPLY  places=14 changed=11 page_sha256=9456eadf072a7252b52f7a3662e3d42f737fd578a2812beaf0f0d6fe9ed17f4a answers_sha256=6dd21eb69d86ee567eb79275d490eb687b88e9fe8316cc8cf8904ea360813cf1 unknown_commands=0
2026-12-03 16:07:09 UTC  DONE  all conditions hold
2026-12-03 16:30:35 UTC  DONE  all conditions hold
```
