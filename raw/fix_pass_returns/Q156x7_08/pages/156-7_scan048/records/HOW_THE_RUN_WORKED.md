# How the run worked: Q156x7_08_156-7_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_08_156-7_048

Page: cote 156-7, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 12:13:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 14 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:08:07 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=35
2026-12-03 12:09:23 UTC  CROP  P01 P01_c01.jpg scan_box=653,38,754,117 size=700x548
2026-12-03 12:09:23 UTC  CROP  P02 P02_c01.jpg scan_box=857,125,1160,188 size=700x146
2026-12-03 12:09:23 UTC  CROP  P03 P03_c01.jpg scan_box=531,196,846,305 size=700x242
2026-12-03 12:09:23 UTC  CROP  P05 P05_c01.jpg scan_box=273,409,735,487 size=700x118
2026-12-03 12:09:23 UTC  CROP  P06 P06_c01.jpg scan_box=904,391,1123,478 size=700x278
2026-12-03 12:09:23 UTC  CROP  P08 P08_c01.jpg scan_box=845,487,1023,557 size=700x275
2026-12-03 12:09:23 UTC  CROP  P09 P09_c01.jpg scan_box=497,575,710,655 size=700x263
2026-12-03 12:09:23 UTC  CROP  P11 P11_c01.jpg scan_box=267,687,435,781 size=700x392
2026-12-03 12:09:24 UTC  CROP  P12 P12_c01.jpg scan_box=438,683,596,779 size=700x425
2026-12-03 12:09:24 UTC  CROP  P14 P14_c01.jpg scan_box=1203,882,1285,935 size=700x452
2026-12-03 12:09:24 UTC  CROP  P16 P16_c01.jpg scan_box=688,1113,933,1196 size=700x237
2026-12-03 12:09:24 UTC  CROP  P19 P19_c01.jpg scan_box=702,1243,908,1328 size=700x289
2026-12-03 12:09:24 UTC  CROP  P19 P19_c02.jpg scan_box=791,1314,1049,1450 size=700x369
2026-12-03 12:09:24 UTC  CROP  P31 P31_c01.jpg scan_box=1136,1705,1273,1782 size=700x393
2026-12-03 12:09:25 UTC  CROP  P33 P33_c01.jpg scan_box=746,1820,1228,1886 size=700x96
2026-12-03 12:09:25 UTC  CROP  P35 P35_c01.jpg scan_box=359,2126,511,2234 size=700x497
2026-12-03 12:09:25 UTC  CROP  P35 P35_c02.jpg scan_box=1442,1972,1608,2091 size=700x502
2026-12-03 12:09:25 UTC  CROP  P36 P36_c01.jpg scan_box=23,1108,200,1297 size=656x700
2026-12-03 12:09:25 UTC  CROP  P37 P37_c01.jpg scan_box=18,1290,350,1825 size=434x700
2026-12-03 12:09:25 UTC  CROP  P38 P38_c01.jpg scan_box=48,1876,300,2121 size=700x681 on=G05
2026-12-03 12:10:12 UTC  CROP  P35 P35_c03.jpg scan_box=371,2013,532,2124 size=700x483
2026-12-03 12:10:50 UTC  READINGS  places=21 letters=42 seen_sha256=a595effe500696df25d5fced8e5f68ed56fa4648b8944ce720cba36d0a126a5d
2026-12-03 12:12:20 UTC  CROP  P38 P38_c02.jpg scan_box=23,1658,510,2049 size=700x562 on=page.jpg
2026-12-03 12:13:18 UTC  APPLY  places=21 changed=4 page_sha256=1d6c85a51104c1ccb868cf926069f49b71ff30eff223248e5098b7739e1b9367 answers_sha256=3cba8f54643ff0c5ab67406f6fbc85818b27457e20e675e97aa5dc30868dce20 unknown_commands=0
2026-12-03 12:13:18 UTC  DONE  all conditions hold
```
