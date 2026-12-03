# How the run worked: Q156x6_05_156-6_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_05_156-6_056

Page: cote 156-6, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 13:10:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 10 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:00:12 UTC  PLACES  places=26 pictures=6 his=10 placed_by_map=30
2026-12-03 13:02:28 UTC  CROP  P01 P01_c01.jpg scan_box=140,168,466,281 size=700x243
2026-12-03 13:02:29 UTC  CROP  P01 P01_c02.jpg scan_box=1266,29,1652,173 size=700x261
2026-12-03 13:02:29 UTC  CROP  P02 P02_c01.jpg scan_box=1000,168,1119,277 size=700x641
2026-12-03 13:02:29 UTC  CROP  P03 P03_c01.jpg scan_box=1440,189,1583,281 size=700x450
2026-12-03 13:02:29 UTC  CROP  P05 P05_c01.jpg scan_box=269,391,503,490 size=700x296
2026-12-03 13:02:29 UTC  CROP  P07 P07_c01.jpg scan_box=573,371,673,464 size=700x651
2026-12-03 13:02:29 UTC  CROP  P08 P08_c01.jpg scan_box=1199,456,1369,541 size=700x350
2026-12-03 13:02:30 UTC  CROP  P09 P09_c01.jpg scan_box=274,693,574,812 size=700x278
2026-12-03 13:02:30 UTC  CROP  P11 P11_c01.jpg scan_box=587,774,1315,872 size=700x94
2026-12-03 13:02:30 UTC  CROP  P14 P14_c01.jpg scan_box=261,962,613,1075 size=700x225
2026-12-03 13:02:30 UTC  CROP  P15 P15_c01.jpg scan_box=905,880,1389,968 size=700x127
2026-12-03 13:02:30 UTC  CROP  P15 P15_c02.jpg scan_box=1138,928,1597,1046 size=700x180
2026-12-03 13:02:30 UTC  CROP  P15 P15_c03.jpg scan_box=289,1076,694,1177 size=700x175
2026-12-03 13:02:31 UTC  CROP  P16 P16_c01.jpg scan_box=1132,1121,1501,1258 size=700x260
2026-12-03 13:02:31 UTC  CROP  P18 P18_c01.jpg scan_box=590,1365,1300,1476 size=700x109
2026-12-03 13:02:31 UTC  CROP  P19 P19_c01.jpg scan_box=1310,1410,1643,1499 size=700x187
2026-12-03 13:02:31 UTC  CROP  P20 P20_c01.jpg scan_box=294,1708,592,1815 size=700x251 on=G06
2026-12-03 13:02:31 UTC  CROP  P21 P21_c01.jpg scan_box=1260,1664,1395,1736 size=700x373 on=G06
2026-12-03 13:02:31 UTC  CROP  P22 P22_c01.jpg scan_box=489,1815,611,1909 size=700x539
2026-12-03 13:02:32 UTC  CROP  P23 P23_c01.jpg scan_box=692,1784,811,1883 size=700x582
2026-12-03 13:02:32 UTC  CROP  P24 P24_c01.jpg scan_box=974,1883,1143,1972 size=700x369
2026-12-03 13:02:32 UTC  CROP  P25 P25_c01.jpg scan_box=521,2008,640,2109 size=700x594
2026-12-03 13:02:32 UTC  CROP  P26 P26_c01.jpg scan_box=1355,1978,1450,2073 size=700x700
2026-12-03 13:02:32 UTC  CROP  P27 P27_c01.jpg scan_box=469,2082,649,2182 size=700x389
2026-12-03 13:02:32 UTC  CROP  P29 P29_c01.jpg scan_box=1246,2067,1513,2189 size=700x320
2026-12-03 13:02:33 UTC  CROP  P30 P30_c01.jpg scan_box=1052,2173,1252,2278 size=700x368
2026-12-03 13:04:27 UTC  READINGS  places=26 letters=49 seen_sha256=8d9f003853ea38b4cf2cab1093e95abf69b71471f69a45eb5ad51f819250555d
2026-12-03 13:07:05 UTC  CROP  P15 P15_c04.jpg scan_box=1215,888,1337,948 size=700x344
2026-12-03 13:07:05 UTC  CROP  P15 P15_c05.jpg scan_box=928,985,1355,1081 size=700x157 on=G03
2026-12-03 13:07:05 UTC  CROP  P16 P16_c02.jpg scan_box=1063,1205,1273,1287 size=700x273
2026-12-03 13:07:05 UTC  CROP  P07 P07_c02.jpg scan_box=983,532,1067,618 size=684x700
2026-12-03 13:07:06 UTC  CROP  P20 P20_c02.jpg scan_box=1083,1672,1157,1751 size=656x700 on=G06
2026-12-03 13:10:06 UTC  APPLY  places=26 changed=11 page_sha256=fab74255a92abf16075ab6f0104678449ec10ecb1b831c14692141ef873f4e68 answers_sha256=66c103123bed42e45e7a7919409abde138573adf7d52be62f7bf3149c033f21a unknown_commands=0
2026-12-03 13:10:07 UTC  DONE  all conditions hold
```
