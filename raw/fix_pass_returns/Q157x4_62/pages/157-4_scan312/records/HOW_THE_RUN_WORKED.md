# How the run worked: Q157x4_62_157-4_312

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_62_157-4_312

Page: cote 157-4, scan 312. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:08:29 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=19
2026-12-03 17:10:16 UTC  CROP  P02 P02_c01.jpg scan_box=688,250,1012,349 size=700x214
2026-12-03 17:10:16 UTC  CROP  P03 P03_c01.jpg scan_box=638,480,780,556 size=700x375
2026-12-03 17:10:17 UTC  CROP  P05 P05_c01.jpg scan_box=1165,789,1236,865 size=654x700
2026-12-03 17:10:17 UTC  CROP  P08 P08_c01.jpg scan_box=239,1074,388,1184 size=700x517
2026-12-03 17:10:17 UTC  CROP  P10 P10_c01.jpg scan_box=251,1211,430,1306 size=700x372
2026-12-03 17:10:17 UTC  CROP  P11 P11_c01.jpg scan_box=1069,1349,1265,1461 size=700x400
2026-12-03 17:10:18 UTC  CROP  P13 P13_c01.jpg scan_box=855,1830,1495,1954 size=700x136
2026-12-03 17:10:18 UTC  CROP  P14 P14_c01.jpg scan_box=249,2015,681,2156 size=700x228
2026-12-03 17:10:18 UTC  CROP  P15 P15_c01.jpg scan_box=1089,1900,1359,2045 size=700x376
2026-12-03 17:10:18 UTC  CROP  P16 P16_c01.jpg scan_box=358,2090,694,2253 size=700x340
2026-12-03 17:10:18 UTC  CROP  P17 P17_c01.jpg scan_box=407,2215,513,2333 size=629x700
2026-12-03 17:10:19 UTC  CROP  P20 P20_c01.jpg scan_box=37,1153,383,1676 size=463x700 on=G03
2026-12-03 17:10:19 UTC  CROP  P21 P21_c01.jpg scan_box=37,1918,520,2344 size=700x617 on=G04
2026-12-03 17:10:19 UTC  CROP  P21 P21_c02.jpg scan_box=451,1678,965,2118 size=700x599 on=G04
2026-12-03 17:10:19 UTC  CROP  X01 X01_c01.jpg scan_box=669,581,769,741 size=438x700 on=G02
2026-12-03 17:12:58 UTC  CROP  P13 P13_c02.jpg scan_box=1180,1827,1496,1933 size=700x235
2026-12-03 17:13:57 UTC  READINGS  places=13 letters=13 seen_sha256=a90cf97de1d30aa87d0a8926975bb16b879c0c5e86883780871825497b09d876
2026-12-03 17:19:53 UTC  APPLY  places=13 changed=11 page_sha256=1c6aa6a1e37b43b47eb1c025e67d4a7bcf2c04c149781f18fbe1ba8b59a6635b answers_sha256=747a19853db44ddf08dad2657ff1af76fdef39e23a4ac4eb81357ebf49ce542d unknown_commands=0
2026-12-03 17:19:53 UTC  DONE  all conditions hold
```
