# How the run worked: FIXA75_77_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA75_77_012

Page: cote 77, scan 12. Written by tools/done.py from out/progress.log, 2026-12-01 15:48:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:34:45 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=11
2026-12-01 15:35:24 UTC  CROP  P01 P01_c01.jpg scan_box=120,12,478,152 size=700x274
2026-12-01 15:35:24 UTC  CROP  P01 P01_c02.jpg scan_box=274,52,532,178 size=700x342
2026-12-01 15:35:24 UTC  CROP  P01 P01_c03.jpg scan_box=506,16,1002,175 size=700x224
2026-12-01 15:35:24 UTC  CROP  P02 P02_c01.jpg scan_box=1032,38,1116,117 size=700x658
2026-12-01 15:35:24 UTC  CROP  P03 P03_c01.jpg scan_box=1537,63,1663,149 size=700x478
2026-12-01 15:35:24 UTC  CROP  P06 P06_c01.jpg scan_box=282,449,586,549 size=700x230
2026-12-01 15:35:24 UTC  CROP  P07 P07_c01.jpg scan_box=727,578,845,677 size=700x587
2026-12-01 15:35:25 UTC  CROP  P09 P09_c01.jpg scan_box=1379,704,1599,814 size=700x350
2026-12-01 15:35:25 UTC  CROP  P12 P12_c01.jpg scan_box=1123,1068,1302,1148 size=700x313
2026-12-01 15:35:25 UTC  CROP  P12 P12_c02.jpg scan_box=1328,1084,1554,1166 size=700x254
2026-12-01 15:35:25 UTC  CROP  P15 P15_c01.jpg scan_box=651,1672,861,1746 size=700x247
2026-12-01 15:35:25 UTC  CROP  P15 P15_c02.jpg scan_box=844,1672,1007,1741 size=700x296
2026-12-01 15:35:25 UTC  CROP  P16 P16_c01.jpg scan_box=474,1740,850,1877 size=700x255
2026-12-01 15:35:25 UTC  CROP  P19 P19_c01.jpg scan_box=408,2097,800,2182 size=700x152
2026-12-01 15:35:25 UTC  CROP  P19 P19_c02.jpg scan_box=771,2101,1047,2203 size=700x259
2026-12-01 15:35:25 UTC  CROP  P19 P19_c03.jpg scan_box=1049,2105,1362,2202 size=700x217
2026-12-01 15:35:25 UTC  CROP  P20 P20_c01.jpg scan_box=327,2271,523,2356 size=700x304
2026-12-01 15:35:25 UTC  CROP  P20 P20_c02.jpg scan_box=589,2268,877,2352 size=700x204
2026-12-01 15:35:55 UTC  CROP  P01 P01_c04.jpg scan_box=481,12,898,99 size=700x146
2026-12-01 15:35:55 UTC  CROP  P01 P01_c05.jpg scan_box=872,58,1027,133 size=700x339
2026-12-01 15:35:55 UTC  CROP  P12 P12_c03.jpg scan_box=940,1062,1486,1172 size=700x141
2026-12-01 15:35:55 UTC  CROP  P15 P15_c03.jpg scan_box=865,1670,993,1740 size=700x383
2026-12-01 15:35:56 UTC  CROP  P16 P16_c02.jpg scan_box=676,1756,796,1881 size=672x700
2026-12-01 15:35:56 UTC  CROP  P19 P19_c04.jpg scan_box=743,2099,849,2181 size=700x542
2026-12-01 15:35:56 UTC  CROP  P20 P20_c03.jpg scan_box=436,2275,519,2354 size=700x666
2026-12-01 15:36:19 UTC  READINGS  places=11 letters=18 seen_sha256=eb1d3e47ae7f1d92c03b8cae1191e780519d5cd99c348ef8c36d081d996c2b46
2026-12-01 15:37:38 UTC  CROP  P01 P01_c06.jpg scan_box=282,56,491,144 size=700x295
2026-12-01 15:37:38 UTC  CROP  P01 P01_c07.jpg scan_box=866,58,1004,127 size=700x350
2026-12-01 15:37:38 UTC  CROP  P02 P02_c02.jpg scan_box=1475,447,1565,539 size=685x700 on=G02
2026-12-01 15:37:38 UTC  CROP  P12 P12_c04.jpg scan_box=1126,1067,1313,1157 size=700x337
2026-12-01 15:37:38 UTC  CROP  P12 P12_c05.jpg scan_box=446,1176,905,1265 size=700x136
2026-12-01 15:37:38 UTC  CROP  P19 P19_c05.jpg scan_box=748,2095,861,2192 size=700x601
2026-12-01 15:37:38 UTC  CROP  P20 P20_c04.jpg scan_box=328,2237,547,2357 size=700x384
2026-12-01 15:39:05 UTC  APPLY  places=11 changed=6 page_sha256=c59d89c5a329ade56f57b14ebcb6ae8e490a7b6ba6ee14613ccc34fb23f60ea6 answers_sha256=2a72be92bbb01faf9a84a4d3f2513be892069c15d500e4eaf4460f590f4cb5bb unknown_commands=0
2026-12-01 15:39:05 UTC  DONE  all conditions hold
2026-12-01 15:48:20 UTC  DONE  all conditions hold
```
