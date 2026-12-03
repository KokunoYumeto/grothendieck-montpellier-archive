# How the run worked: Q32_08_32_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_08_32_048

Page: cote 32, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 18:44:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:32:20 UTC  PLACES  places=23 pictures=7 his=3 placed_by_map=39
2026-12-03 18:33:48 UTC  CROP  P02 P02_c01.jpg scan_box=547,35,630,111 size=700x641
2026-12-03 18:33:48 UTC  CROP  P03 P03_c01.jpg scan_box=492,113,586,188 size=700x559
2026-12-03 18:33:48 UTC  CROP  P03 P03_c02.jpg scan_box=891,109,1132,225 size=700x337
2026-12-03 18:33:48 UTC  CROP  P05 P05_c01.jpg scan_box=248,248,313,496 size=183x700 on=page.jpg
2026-12-03 18:33:48 UTC  CROP  P06 P06_c01.jpg scan_box=300,550,582,651 size=700x251
2026-12-03 18:33:48 UTC  CROP  P07 P07_c01.jpg scan_box=568,599,751,660 size=700x233
2026-12-03 18:33:49 UTC  CROP  P09 P09_c01.jpg scan_box=853,593,1012,666 size=700x321
2026-12-03 18:33:49 UTC  CROP  P12 P12_c01.jpg scan_box=738,662,913,784 size=700x488
2026-12-03 18:33:49 UTC  CROP  P14 P14_c01.jpg scan_box=897,772,1186,869 size=700x235
2026-12-03 18:33:49 UTC  CROP  P16 P16_c01.jpg scan_box=1463,772,1629,873 size=700x426
2026-12-03 18:33:49 UTC  CROP  P22 P22_c01.jpg scan_box=807,952,1374,1030 size=700x96
2026-12-03 18:33:50 UTC  CROP  P33 P33_c01.jpg scan_box=623,1613,754,1710 size=700x518
2026-12-03 18:33:50 UTC  CROP  P34 P34_c01.jpg scan_box=701,1841,785,1924 size=700x692
2026-12-03 18:33:50 UTC  CROP  P35 P35_c01.jpg scan_box=1026,1844,1099,1905 size=700x585
2026-12-03 18:33:50 UTC  CROP  P36 P36_c01.jpg scan_box=917,1957,999,2021 size=700x546
2026-12-03 18:33:50 UTC  CROP  P37 P37_c01.jpg scan_box=1206,1905,1294,2001 size=642x700
2026-12-03 18:33:50 UTC  CROP  P38 P38_c01.jpg scan_box=42,2000,228,2125 size=700x470
2026-12-03 18:33:51 UTC  CROP  P39 P39_c01.jpg scan_box=228,2012,785,2087 size=700x94
2026-12-03 18:33:51 UTC  CROP  P39 P39_c02.jpg scan_box=938,2005,1425,2079 size=700x106
2026-12-03 18:33:51 UTC  CROP  P41 P41_c01.jpg scan_box=24,659,286,978 size=575x700 on=G02
2026-12-03 18:33:51 UTC  CROP  P43 P43_c01.jpg scan_box=39,1326,260,1485 size=700x504 on=M01
2026-12-03 18:33:51 UTC  CROP  P44 P44_c01.jpg scan_box=96,1686,739,1766 size=700x87 on=G05
2026-12-03 18:33:51 UTC  CROP  P46 P46_c01.jpg scan_box=1263,1895,1654,1964 size=700x124 on=G06
2026-12-03 18:35:18 UTC  READINGS  places=23 letters=46 seen_sha256=7860711053a2362e79c3b044fb35319c6592c78297a0e9205f703a72a8982f75
2026-12-03 18:37:01 UTC  CROP  P39 P39_c03.jpg scan_box=771,2009,944,2082 size=700x295
2026-12-03 18:37:01 UTC  CROP  P39 P39_c04.jpg scan_box=1273,2005,1344,2072 size=700x661
2026-12-03 18:37:01 UTC  CROP  P44 P44_c02.jpg scan_box=730,1668,964,1753 size=700x254 on=G05
2026-12-03 18:37:01 UTC  CROP  P20 P20_c01.jpg scan_box=937,863,1142,939 size=700x260
2026-12-03 18:37:01 UTC  CROP  X01 X01_c01.jpg scan_box=1340,1925,1528,1963 size=700x141 on=G06
2026-12-03 18:41:41 UTC  APPLY  places=23 changed=9 page_sha256=06433a5d5e2b35ebd19cadd72d3b0400bc9ba06c8f69b36024a15ad2bbf5646e answers_sha256=f8ea1be4689b2cb8f4ba5ce81bdfdcac239c1502121cf0958a05501c6d9a1e8e unknown_commands=0
2026-12-03 18:41:41 UTC  DONE  all conditions hold
2026-12-03 18:44:46 UTC  DONE  all conditions hold
```
