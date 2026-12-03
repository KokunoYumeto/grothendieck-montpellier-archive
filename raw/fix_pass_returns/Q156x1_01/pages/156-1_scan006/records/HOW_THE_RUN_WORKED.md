# How the run worked: Q156x1_01_156-1_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_01_156-1_006

Page: cote 156-1, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 19:30:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 27 |
| low | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:19:39 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=42
2026-12-03 19:20:57 UTC  CROP  P01 P01_c01.jpg scan_box=902,92,1107,186 size=700x321
2026-12-03 19:20:57 UTC  CROP  P02 P02_c01.jpg scan_box=373,315,750,374 size=700x110
2026-12-03 19:20:58 UTC  CROP  P04 P04_c01.jpg scan_box=406,472,618,573 size=700x333
2026-12-03 19:20:58 UTC  CROP  P04 P04_c02.jpg scan_box=1343,473,1612,554 size=700x211
2026-12-03 19:20:58 UTC  CROP  P05 P05_c01.jpg scan_box=924,614,1089,676 size=700x263
2026-12-03 19:20:58 UTC  CROP  P06 P06_c01.jpg scan_box=242,753,373,837 size=700x449
2026-12-03 19:20:58 UTC  CROP  P07 P07_c01.jpg scan_box=430,764,570,837 size=700x365
2026-12-03 19:20:58 UTC  CROP  P08 P08_c01.jpg scan_box=782,748,1007,824 size=700x236
2026-12-03 19:20:59 UTC  CROP  P09 P09_c01.jpg scan_box=1074,737,1535,829 size=700x140
2026-12-03 19:20:59 UTC  CROP  P12 P12_c01.jpg scan_box=240,930,422,1000 size=700x269
2026-12-03 19:20:59 UTC  CROP  P14 P14_c01.jpg scan_box=1218,879,1425,973 size=700x318
2026-12-03 19:20:59 UTC  CROP  P15 P15_c01.jpg scan_box=771,991,1012,1076 size=700x247
2026-12-03 19:20:59 UTC  CROP  P17 P17_c01.jpg scan_box=1264,1061,1509,1145 size=700x240
2026-12-03 19:20:59 UTC  CROP  P19 P19_c01.jpg scan_box=635,1185,806,1293 size=700x442
2026-12-03 19:21:00 UTC  CROP  P20 P20_c01.jpg scan_box=401,1277,812,1381 size=700x177
2026-12-03 19:21:00 UTC  CROP  P20 P20_c02.jpg scan_box=997,1224,1659,1332 size=700x114
2026-12-03 19:21:00 UTC  CROP  P22 P22_c01.jpg scan_box=232,1516,425,1628 size=700x406
2026-12-03 19:21:00 UTC  CROP  P24 P24_c01.jpg scan_box=1265,1453,1554,1555 size=700x247
2026-12-03 19:21:00 UTC  CROP  P25 P25_c01.jpg scan_box=573,1589,887,1698 size=700x243
2026-12-03 19:21:00 UTC  CROP  P26 P26_c01.jpg scan_box=918,1605,1018,1678 size=700x511
2026-12-03 19:21:01 UTC  CROP  P27 P27_c01.jpg scan_box=1053,1543,1346,1647 size=700x248
2026-12-03 19:21:32 UTC  CROP  P19 P19_c02.jpg scan_box=398,1182,606,1301 size=700x400
2026-12-03 19:21:33 UTC  CROP  P28 P28_c01.jpg scan_box=531,1727,615,1816 size=661x700
2026-12-03 19:21:33 UTC  CROP  P29 P29_c01.jpg scan_box=608,1738,793,1826 size=700x333
2026-12-03 19:21:33 UTC  CROP  P31 P31_c01.jpg scan_box=1215,1684,1471,1770 size=700x235 on=G06
2026-12-03 19:21:33 UTC  CROP  P32 P32_c01.jpg scan_box=753,1837,861,1920 size=700x538 on=G06
2026-12-03 19:21:33 UTC  CROP  P35 P35_c01.jpg scan_box=263,1933,658,2018 size=700x151 on=G06
2026-12-03 19:21:33 UTC  CROP  P36 P36_c01.jpg scan_box=857,1915,1187,2004 size=700x189 on=G06
2026-12-03 19:21:33 UTC  CROP  P37 P37_c01.jpg scan_box=1062,1951,1169,2063 size=669x700 on=G06
2026-12-03 19:21:34 UTC  CROP  P39 P39_c01.jpg scan_box=690,2091,1099,2189 size=700x168
2026-12-03 19:21:34 UTC  CROP  P39 P39_c02.jpg scan_box=1243,2065,1502,2156 size=700x246
2026-12-03 19:21:34 UTC  CROP  P40 P40_c01.jpg scan_box=410,2197,610,2270 size=700x256
2026-12-03 19:21:34 UTC  CROP  P42 P42_c01.jpg scan_box=1178,2278,1345,2340 size=700x260
2026-12-03 19:21:34 UTC  CROP  P43 P43_c01.jpg scan_box=27,861,220,1264 size=335x700
2026-12-03 19:21:34 UTC  CROP  P45 P45_c01.jpg scan_box=0,1343,447,1822 size=653x700
2026-12-03 19:21:34 UTC  CROP  P46 P46_c01.jpg scan_box=63,1343,399,1650 size=700x640
2026-12-03 19:21:35 UTC  CROP  X01 X01_c01.jpg scan_box=255,372,626,474 size=700x192 on=G01
2026-12-03 19:21:35 UTC  CROP  X02 X02_c01.jpg scan_box=1335,2205,1646,2291 size=700x194 on=G06
2026-12-03 19:22:32 UTC  READINGS  places=32 letters=63 seen_sha256=2d52e01078cf8426d1e51a3309d65eac24181a8c3bb66708e9b5f4754eed6e56
2026-12-03 19:28:38 UTC  APPLY  places=32 changed=23 page_sha256=810014036df4068d0253b66895741793ffb0fe96191f30d681268ce8bed3be84 answers_sha256=4d0eaeb3db214600680e1a16982541a6285764c215223a9211744af98eb45bcf unknown_commands=0
2026-12-03 19:28:38 UTC  DONE  all conditions hold
2026-12-03 19:30:11 UTC  DONE  all conditions hold
```
