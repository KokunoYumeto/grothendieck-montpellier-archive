# How the run worked: Q46_13_46_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_13_46_032

Page: cote 46, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 14:42:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:31:56 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=25
2026-12-03 14:33:34 UTC  CROP  P02 P02_c01.jpg scan_box=811,167,933,222 size=700x316
2026-12-03 14:33:34 UTC  CROP  P03 P03_c01.jpg scan_box=565,255,872,341 size=700x196
2026-12-03 14:33:34 UTC  CROP  P03 P03_c02.jpg scan_box=893,208,1246,316 size=700x214
2026-12-03 14:33:35 UTC  CROP  P04 P04_c01.jpg scan_box=351,371,779,457 size=700x141
2026-12-03 14:33:35 UTC  CROP  P07 P07_c01.jpg scan_box=815,700,919,778 size=700x525
2026-12-03 14:33:35 UTC  CROP  P08 P08_c01.jpg scan_box=1171,692,1345,770 size=700x314
2026-12-03 14:33:35 UTC  CROP  P09 P09_c01.jpg scan_box=1352,702,1456,769 size=700x451
2026-12-03 14:33:35 UTC  CROP  P10 P10_c01.jpg scan_box=1263,791,1444,847 size=700x217
2026-12-03 14:33:36 UTC  CROP  P12 P12_c01.jpg scan_box=1264,946,1347,1004 size=700x489
2026-12-03 14:33:36 UTC  CROP  P13 P13_c01.jpg scan_box=600,1071,1060,1178 size=700x163
2026-12-03 14:33:36 UTC  CROP  P14 P14_c01.jpg scan_box=579,1206,712,1267 size=700x321
2026-12-03 14:33:36 UTC  CROP  P15 P15_c01.jpg scan_box=910,1349,1378,1434 size=700x127
2026-12-03 14:33:36 UTC  CROP  P16 P16_c01.jpg scan_box=387,1432,527,1500 size=700x340
2026-12-03 14:33:36 UTC  CROP  P18 P18_c01.jpg scan_box=605,1694,1117,1771 size=700x105
2026-12-03 14:33:37 UTC  CROP  P23 P23_c01.jpg scan_box=956,2057,1109,2112 size=700x252
2026-12-03 14:33:37 UTC  CROP  P24 P24_c01.jpg scan_box=619,2101,689,2141 size=700x400
2026-12-03 14:33:37 UTC  CROP  P25 P25_c01.jpg scan_box=1104,2089,1298,2142 size=700x191
2026-12-03 14:33:37 UTC  CROP  P26 P26_c01.jpg scan_box=106,1549,378,1798 size=700x641
2026-12-03 14:33:37 UTC  CROP  P27 P27_c01.jpg scan_box=29,435,381,631 size=700x390
2026-12-03 14:33:37 UTC  CROP  P27 P27_c02.jpg scan_box=24,627,521,808 size=700x255
2026-12-03 14:36:07 UTC  READINGS  places=19 letters=37 seen_sha256=eedebfc068b44e354bb6e5331d6412424799de495a170f8e2bbd99916b1ef0e3
2026-12-03 14:38:38 UTC  CROP  P06 P06_c01.jpg scan_box=641,410,1212,475 size=700x80
2026-12-03 14:38:38 UTC  CROP  P27 P27_c03.jpg scan_box=3,473,542,767 size=700x382 on=page.jpg
2026-12-03 14:38:38 UTC  CROP  X01 X01_c01.jpg scan_box=867,1546,1051,1651 size=700x399 on=G03
2026-12-03 14:38:38 UTC  CROP  X02 X02_c01.jpg scan_box=1292,1936,1568,2017 size=700x205 on=G05
2026-12-03 14:38:38 UTC  CROP  X03 X03_c01.jpg scan_box=355,904,520,1059 size=700x658 on=G02
2026-12-03 14:38:39 UTC  CROP  X04 X04_c01.jpg scan_box=596,1744,1203,1806 size=700x71 on=G05
2026-12-03 14:38:39 UTC  CROP  X05 X05_c01.jpg scan_box=1103,1883,1538,1946 size=700x101 on=G05
2026-12-03 14:42:03 UTC  APPLY  places=19 changed=14 page_sha256=7e65fd5ee2bace8cfb9fc78b726e459691a8714ecb3411526fbb1f480343b794 answers_sha256=badf9634e704e5a593c9b8a7e58f5dc4034f2c6a2f2c7caae3746037d53f128e unknown_commands=0
2026-12-03 14:42:03 UTC  DONE  all conditions hold
```
