# How the run worked: FIXA79_77_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA79_77_052

Page: cote 77, scan 52. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:27:57 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=20
2026-12-01 15:28:26 UTC  CROP  P02 P02_c01.jpg scan_box=777,18,983,135 size=700x398
2026-12-01 15:28:26 UTC  CROP  P03 P03_c01.jpg scan_box=652,148,739,216 size=700x547
2026-12-01 15:28:26 UTC  CROP  P05 P05_c01.jpg scan_box=512,229,927,350 size=700x204
2026-12-01 15:28:26 UTC  CROP  P05 P05_c02.jpg scan_box=920,222,1629,348 size=700x124
2026-12-01 15:28:26 UTC  CROP  P09 P09_c01.jpg scan_box=282,539,340,631 size=441x700
2026-12-01 15:28:26 UTC  CROP  P10 P10_c01.jpg scan_box=420,524,659,611 size=700x255
2026-12-01 15:28:27 UTC  CROP  P13 P13_c01.jpg scan_box=1210,581,1290,672 size=615x700
2026-12-01 15:28:27 UTC  CROP  P15 P15_c01.jpg scan_box=1027,665,1135,760 size=700x616
2026-12-01 15:28:27 UTC  CROP  P16 P16_c01.jpg scan_box=817,802,871,873 size=532x700
2026-12-01 15:28:27 UTC  CROP  P17 P17_c01.jpg scan_box=1231,757,1314,843 size=676x700
2026-12-01 15:28:27 UTC  CROP  P18 P18_c01.jpg scan_box=602,919,660,1022 size=394x700
2026-12-01 15:28:27 UTC  CROP  P19 P19_c01.jpg scan_box=685,1053,841,1148 size=700x426
2026-12-01 15:28:27 UTC  CROP  P20 P20_c01.jpg scan_box=364,1150,762,1246 size=700x169
2026-12-01 15:28:27 UTC  CROP  P20 P20_c02.jpg scan_box=749,1140,979,1237 size=700x295
2026-12-01 15:28:43 UTC  CROP  P21 P21_c01.jpg scan_box=527,1321,875,1457 size=700x274
2026-12-01 15:28:44 UTC  CROP  P21 P21_c02.jpg scan_box=848,1272,1199,1414 size=700x283
2026-12-01 15:28:44 UTC  CROP  P21 P21_c03.jpg scan_box=1178,1271,1548,1392 size=700x229
2026-12-01 15:28:44 UTC  CROP  P21 P21_c04.jpg scan_box=818,1407,1318,1526 size=700x167
2026-12-01 15:28:44 UTC  CROP  P22 P22_c01.jpg scan_box=855,1548,1129,1695 size=700x376
2026-12-01 15:28:44 UTC  CROP  P22 P22_c02.jpg scan_box=1111,1490,1487,1641 size=700x281
2026-12-01 15:28:44 UTC  CROP  P25 P25_c01.jpg scan_box=1187,1672,1493,1763 size=700x208
2026-12-01 15:28:44 UTC  CROP  P26 P26_c01.jpg scan_box=277,1813,562,1890 size=700x189
2026-12-01 15:28:44 UTC  CROP  P27 P27_c01.jpg scan_box=818,1779,1053,1871 size=700x274
2026-12-01 15:28:44 UTC  CROP  P28 P28_c01.jpg scan_box=1502,1745,1594,1823 size=700x593
2026-12-01 15:28:44 UTC  CROP  P30 P30_c01.jpg scan_box=1468,1817,1588,1914 size=700x566
2026-12-01 15:28:44 UTC  CROP  P32 P32_c01.jpg scan_box=260,2098,366,2181 size=700x548
2026-12-01 15:29:01 UTC  CROP  P22 P22_c03.jpg scan_box=276,1555,916,1695 size=700x153 on=G05
2026-12-01 15:29:01 UTC  CROP  P05 P05_c03.jpg scan_box=1203,230,1611,336 size=700x182
2026-12-01 15:29:28 UTC  READINGS  places=20 letters=34 seen_sha256=142870aec0f2693f54af0f3737ac8b06db10a2f3ad9455bf6548c6b66c938dfa
2026-12-01 15:29:50 UTC  CROP  P18 P18_c02.jpg scan_box=656,866,1118,981 size=700x174
2026-12-01 15:29:50 UTC  CROP  P05 P05_c04.jpg scan_box=1333,235,1624,334 size=700x238
2026-12-01 15:29:50 UTC  CROP  P22 P22_c04.jpg scan_box=1322,1484,1418,1617 size=505x700
2026-12-01 15:30:45 UTC  APPLY  places=20 changed=7 page_sha256=7809b1aeaa34712c5bbec6045ab0b16261a67d8abfcc0d3b95a92c0ccfe95c8f answers_sha256=96610de510f14723a1e49c89a0104c21d8db5b62588396a11abd80c078c83108 unknown_commands=0
2026-12-01 15:31:01 UTC  DONE  all conditions hold
2026-12-01 15:43:09 UTC  DONE  all conditions hold
```
