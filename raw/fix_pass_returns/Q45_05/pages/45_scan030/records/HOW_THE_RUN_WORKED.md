# How the run worked: Q45_05_45_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_05_45_030

Page: cote 45, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 2 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:53 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=18
2026-12-03 15:54:23 UTC  CROP  P01 P01_c01.jpg scan_box=350,42,584,114 size=700x215
2026-12-03 15:54:23 UTC  CROP  P02 P02_c01.jpg scan_box=315,134,568,223 size=700x246
2026-12-03 15:54:23 UTC  CROP  P02 P02_c02.jpg scan_box=705,128,1131,222 size=700x154
2026-12-03 15:54:24 UTC  CROP  P03 P03_c01.jpg scan_box=466,367,955,496 size=700x185
2026-12-03 15:54:24 UTC  CROP  P04 P04_c01.jpg scan_box=1595,143,1981,251 size=700x196
2026-12-03 15:54:24 UTC  CROP  P04 P04_c02.jpg scan_box=1728,231,2129,419 size=700x328
2026-12-03 15:54:24 UTC  CROP  P05 P05_c01.jpg scan_box=1480,472,1751,674 size=700x522
2026-12-03 15:54:25 UTC  CROP  P05 P05_c02.jpg scan_box=1784,470,1959,703 size=526x700
2026-12-03 15:54:25 UTC  CROP  P06 P06_c01.jpg scan_box=331,618,805,783 size=700x244
2026-12-03 15:54:25 UTC  CROP  P07 P07_c01.jpg scan_box=903,751,1059,840 size=700x399
2026-12-03 15:54:25 UTC  CROP  P08 P08_c01.jpg scan_box=987,750,1142,836 size=700x388
2026-12-03 15:54:25 UTC  CROP  P09 P09_c01.jpg scan_box=1053,741,1476,859 size=700x195
2026-12-03 15:54:26 UTC  CROP  P10 P10_c01.jpg scan_box=1392,735,1555,837 size=700x438
2026-12-03 15:54:26 UTC  CROP  P11 P11_c01.jpg scan_box=1471,723,1648,815 size=700x364
2026-12-03 15:54:26 UTC  CROP  P12 P12_c01.jpg scan_box=587,911,1022,1023 size=700x180
2026-12-03 15:54:26 UTC  CROP  P13 P13_c01.jpg scan_box=1242,988,1322,1067 size=700x691
2026-12-03 15:54:26 UTC  CROP  P14 P14_c01.jpg scan_box=1314,980,1400,1051 size=700x578
2026-12-03 15:54:27 UTC  CROP  P15 P15_c01.jpg scan_box=1428,964,1581,1047 size=700x380
2026-12-03 15:54:27 UTC  CROP  P16 P16_c01.jpg scan_box=1600,955,1737,1036 size=700x414
2026-12-03 15:54:27 UTC  CROP  P17 P17_c01.jpg scan_box=1347,1059,1732,1237 size=700x324
2026-12-03 15:54:27 UTC  CROP  P19 P19_c01.jpg scan_box=635,1143,917,1206 size=700x156
2026-12-03 15:54:27 UTC  CROP  P20 P20_c01.jpg scan_box=594,1221,918,1368 size=700x318
2026-12-03 15:54:28 UTC  CROP  P21 P21_c01.jpg scan_box=981,1181,1362,1277 size=700x176
2026-12-03 15:54:28 UTC  CROP  P23 P23_c01.jpg scan_box=1159,1416,1532,1483 size=700x126
2026-12-03 15:54:28 UTC  CROP  P23 P23_c02.jpg scan_box=1162,1477,1792,1551 size=700x82
2026-12-03 15:54:28 UTC  CROP  P24 P24_c01.jpg scan_box=1779,46,2125,114 size=700x138 on=G01
2026-12-03 15:56:42 UTC  READINGS  places=22 letters=42 seen_sha256=642c8383a29b87212a6bb128e1696294514d8776f690d422ebb734ffdce2eb2f
2026-12-03 15:57:25 UTC  CROP  P06 P06_c02.jpg scan_box=501,723,605,778 size=700x370 on=G04
2026-12-03 15:57:25 UTC  CROP  P21 P21_c02.jpg scan_box=1051,1280,1214,1348 size=700x292 on=G05
2026-12-03 15:57:25 UTC  CROP  P23 P23_c03.jpg scan_box=1393,1485,1501,1543 size=700x376 on=G05
2026-12-03 15:57:25 UTC  CROP  P24 P24_c02.jpg scan_box=1978,52,2070,100 size=700x365 on=G01
2026-12-03 16:04:58 UTC  READINGS  places=22 letters=42 seen_sha256=a784933a0968535882ba7b3b963d294a1e510d17ccaa48705a555bb5443dd315
2026-12-03 16:04:59 UTC  APPLY  places=22 changed=9 page_sha256=d04b5101d1c778c86cbad97c4e94ff53118d47efeb2de6e3249b00971ba7368b answers_sha256=0d2d30c81b55012452ea6e588c4fa8c7b16b03073456eaebe55970c33a07d55e unknown_commands=1
2026-12-03 16:04:59 UTC  DONE  all conditions hold
2026-12-03 16:05:41 UTC  APPLY  places=22 changed=9 page_sha256=d56f789eec9fd5c113704f7b045432dd25b87430bd8eaaaeeff76800b746fb97 answers_sha256=ce96f07e99a9679cc350c984832945c96aeb67d815b8bd15e7ed5d23ce0d207d unknown_commands=0
2026-12-03 16:05:42 UTC  DONE  all conditions hold
2026-12-03 16:12:00 UTC  DONE  all conditions hold
```
