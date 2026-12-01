# How the run worked: P78_06_78_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_06_78_029

Page: cote 78, scan 29. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:39:25 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=15
2026-12-01 18:40:08 UTC  CROP  P03 P03_c01.jpg scan_box=1320,353,1451,450 size=700x518
2026-12-01 18:40:08 UTC  CROP  P05 P05_c01.jpg scan_box=1026,667,1328,800 size=700x308
2026-12-01 18:40:09 UTC  CROP  P07 P07_c01.jpg scan_box=1460,716,1644,790 size=700x282
2026-12-01 18:40:10 UTC  CROP  P08 P08_c01.jpg scan_box=289,851,765,936 size=700x125
2026-12-01 18:40:12 UTC  CROP  P09 P09_c01.jpg scan_box=925,1515,1023,1584 size=700x493
2026-12-01 18:40:13 UTC  CROP  P10 P10_c01.jpg scan_box=957,1560,1263,1716 size=700x357
2026-12-01 18:40:13 UTC  CROP  P11 P11_c01.jpg scan_box=1268,1701,1624,1838 size=700x269
2026-12-01 18:40:14 UTC  CROP  P12 P12_c01.jpg scan_box=1081,1893,1396,2012 size=700x264
2026-12-01 18:40:15 UTC  CROP  P13 P13_c01.jpg scan_box=561,2035,683,2132 size=700x557
2026-12-01 18:40:16 UTC  CROP  P15 P15_c01.jpg scan_box=998,2088,1643,2227 size=700x151
2026-12-01 18:40:16 UTC  CROP  P16 P16_c01.jpg scan_box=55,1080,690,1690 size=700x672
2026-12-01 18:40:48 UTC  CROP  P16 P16_c02.jpg scan_box=286,1128,598,1411 size=700x635
2026-12-01 18:40:48 UTC  CROP  P10 P10_c02.jpg scan_box=1106,1565,1202,1639 size=700x540
2026-12-01 18:40:49 UTC  CROP  P04 P04_c01.jpg scan_box=278,732,394,812 size=700x483
2026-12-01 18:41:49 UTC  READINGS  places=12 letters=24 seen_sha256=377c6e95328b351b001304368fae661bfea2a9095bf10c950a28dcba21abbaa4
2026-12-01 18:43:25 UTC  APPLY  places=12 changed=3 page_sha256=fa3f0b221114863a15c227f8abf3fb6b1493ff14c1fe65f435d426e88dfcef59 answers_sha256=a8aef6921c0a8673b4cdb1646de4887580bee3e8f906f23d0b995ee227e454f1 unknown_commands=0
2026-12-01 18:43:26 UTC  DONE  all conditions hold
```
