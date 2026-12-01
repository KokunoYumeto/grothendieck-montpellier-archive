# How the run worked: FIXA15_43_182

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA15_43_182

Page: cote 43, scan 182. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:50:05 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=15
2026-12-01 10:50:19 UTC  CROP  P01 P01_c01.jpg scan_box=259,146,351,188 size=700x320
2026-12-01 10:50:19 UTC  CROP  P02 P02_c01.jpg scan_box=190,365,342,446 size=700x373
2026-12-01 10:50:19 UTC  CROP  P02 P02_c02.jpg scan_box=472,360,684,446 size=700x284
2026-12-01 10:50:19 UTC  CROP  P03 P03_c01.jpg scan_box=440,573,530,627 size=700x420
2026-12-01 10:50:19 UTC  CROP  P03 P03_c02.jpg scan_box=558,556,760,626 size=700x243
2026-12-01 10:50:19 UTC  CROP  P04 P04_c01.jpg scan_box=361,694,591,771 size=700x234
2026-12-01 10:50:28 UTC  CROP  P04 P04_c02.jpg scan_box=362,781,595,889 size=700x324 on=page.jpg
2026-12-01 10:50:29 UTC  CROP  P05 P05_c01.jpg scan_box=448,1041,849,1098 size=700x100
2026-12-01 10:50:29 UTC  CROP  P05 P05_c02.jpg scan_box=409,1101,855,1220 size=700x187
2026-12-01 10:50:29 UTC  CROP  P07 P07_c01.jpg scan_box=238,1536,375,1612 size=700x388
2026-12-01 10:50:29 UTC  CROP  P10 P10_c01.jpg scan_box=637,1632,856,1704 size=700x230
2026-12-01 10:50:29 UTC  CROP  P13 P13_c01.jpg scan_box=545,2053,638,2103 size=700x376
2026-12-01 10:50:39 UTC  CROP  P14 P14_c01.jpg scan_box=1307,2043,1465,2106 size=700x279
2026-12-01 10:50:39 UTC  CROP  P15 P15_c01.jpg scan_box=807,2088,1097,2144 size=700x135
2026-12-01 10:50:40 UTC  CROP  P11 P11_c01.jpg scan_box=807,1717,1073,1773 size=700x147
2026-12-01 10:50:40 UTC  CROP  P12 P12_c01.jpg scan_box=674,1811,799,1887 size=700x426
2026-12-01 10:50:40 UTC  CROP  P06 P06_c01.jpg scan_box=484,1255,1067,1376 size=700x145
2026-12-01 10:50:40 UTC  CROP  P08 P08_c01.jpg scan_box=417,1525,733,1596 size=700x157
2026-12-01 10:51:03 UTC  READINGS  places=15 letters=24 seen_sha256=2ae5e3312466692abb61dd7e2e15e379ccf86a4d615abab11a84167b8ec8b3ae
2026-12-01 10:51:26 UTC  CROP  P01 P01_c02.jpg scan_box=264,46,341,130 size=642x700
2026-12-01 10:51:26 UTC  CROP  P01 P01_c03.jpg scan_box=596,42,682,125 size=700x676
2026-12-01 10:51:26 UTC  CROP  P05 P05_c03.jpg scan_box=597,1178,678,1219 size=700x354
2026-12-01 10:51:26 UTC  CROP  P09 P09_c01.jpg scan_box=259,1642,396,1714 size=700x368
2026-12-01 10:51:26 UTC  CROP  P12 P12_c02.jpg scan_box=536,1811,912,1880 size=700x128
2026-12-01 10:52:04 UTC  APPLY  places=15 changed=10 page_sha256=a6d475c19917b8897641c94b719755c8955b6b698d467ce943ddc6e64307a0b1 answers_sha256=fcfe6f304082813ebb6a008a0e19a415e2ff7c8d6fda9860919bd4693c817312 unknown_commands=0
2026-12-01 10:52:17 UTC  DONE  all conditions hold
2026-12-01 11:20:11 UTC  DONE  all conditions hold
```
