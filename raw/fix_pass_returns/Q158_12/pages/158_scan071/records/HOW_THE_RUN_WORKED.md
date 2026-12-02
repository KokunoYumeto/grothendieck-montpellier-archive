# How the run worked: Q158_12_158_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_12_158_071

Page: cote 158, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 6 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:11:56 UTC  PLACES  places=32 pictures=4 his=0 placed_by_map=39
2026-12-02 09:13:58 UTC  CROP  P01 P01_c01.jpg scan_box=317,21,485,205 size=639x700
2026-12-02 09:13:59 UTC  CROP  P01 P01_c02.jpg scan_box=568,89,800,177 size=700x266
2026-12-02 09:13:59 UTC  CROP  P02 P02_c01.jpg scan_box=350,220,707,332 size=700x220
2026-12-02 09:13:59 UTC  CROP  P02 P02_c02.jpg scan_box=1098,323,1674,447 size=700x151 on=page.jpg
2026-12-02 09:13:59 UTC  CROP  P03 P03_c01.jpg scan_box=236,369,354,445 size=700x451
2026-12-02 09:13:59 UTC  CROP  P04 P04_c01.jpg scan_box=386,372,466,439 size=700x586
2026-12-02 09:13:59 UTC  CROP  P05 P05_c01.jpg scan_box=836,299,1037,411 size=700x390
2026-12-02 09:14:00 UTC  CROP  P07 P07_c01.jpg scan_box=1409,350,1519,412 size=700x395
2026-12-02 09:14:00 UTC  CROP  P08 P08_c01.jpg scan_box=1240,458,1377,513 size=700x281
2026-12-02 09:14:00 UTC  CROP  P10 P10_c01.jpg scan_box=316,561,434,642 size=700x481
2026-12-02 09:14:00 UTC  CROP  P11 P11_c01.jpg scan_box=722,540,809,612 size=700x579
2026-12-02 09:14:00 UTC  CROP  P13 P13_c01.jpg scan_box=390,711,574,825 size=700x434
2026-12-02 09:14:00 UTC  CROP  P15 P15_c01.jpg scan_box=1268,819,1644,909 size=700x168
2026-12-02 09:14:01 UTC  CROP  P16 P16_c01.jpg scan_box=157,931,909,1068 size=700x128
2026-12-02 09:14:01 UTC  CROP  P16 P16_c02.jpg scan_box=1052,916,1632,1031 size=700x139
2026-12-02 09:14:01 UTC  CROP  P17 P17_c01.jpg scan_box=180,1159,485,1236 size=700x177
2026-12-02 09:14:01 UTC  CROP  P18 P18_c01.jpg scan_box=397,1229,946,1354 size=700x159
2026-12-02 09:14:01 UTC  CROP  P19 P19_c01.jpg scan_box=1338,1221,1434,1298 size=700x561
2026-12-02 09:14:01 UTC  CROP  P20 P20_c01.jpg scan_box=193,1354,296,1441 size=700x591
2026-12-02 09:14:02 UTC  CROP  P21 P21_c01.jpg scan_box=685,1328,843,1460 size=700x585
2026-12-02 09:14:02 UTC  CROP  P23 P23_c01.jpg scan_box=1023,1519,1195,1612 size=700x378
2026-12-02 09:14:37 UTC  CROP  P02 P02_c03.jpg scan_box=1290,191,1674,315 size=700x226 on=page.jpg
2026-12-02 09:14:37 UTC  CROP  P25 P25_c01.jpg scan_box=618,1737,848,1796 size=700x180
2026-12-02 09:14:37 UTC  CROP  P26 P26_c01.jpg scan_box=955,1731,1464,1827 size=700x132
2026-12-02 09:14:37 UTC  CROP  P27 P27_c01.jpg scan_box=1000,1832,1093,1908 size=700x572
2026-12-02 09:14:37 UTC  CROP  P28 P28_c01.jpg scan_box=210,1991,318,2071 size=700x519
2026-12-02 09:14:37 UTC  CROP  P29 P29_c01.jpg scan_box=498,1945,719,2066 size=700x383
2026-12-02 09:14:37 UTC  CROP  P30 P30_c01.jpg scan_box=767,1948,898,2015 size=700x358
2026-12-02 09:14:38 UTC  CROP  P31 P31_c01.jpg scan_box=959,1906,1197,2007 size=700x297
2026-12-02 09:14:38 UTC  CROP  P32 P32_c01.jpg scan_box=488,2020,549,2091 size=601x700
2026-12-02 09:14:38 UTC  CROP  P34 P34_c01.jpg scan_box=788,2030,944,2108 size=700x350
2026-12-02 09:14:38 UTC  CROP  P35 P35_c01.jpg scan_box=970,2015,1092,2093 size=700x448
2026-12-02 09:14:38 UTC  CROP  P37 P37_c01.jpg scan_box=177,2128,351,2221 size=700x374
2026-12-02 09:14:38 UTC  CROP  P38 P38_c01.jpg scan_box=477,2147,603,2199 size=700x289
2026-12-02 09:14:39 UTC  CROP  P39 P39_c01.jpg scan_box=1504,2047,1629,2127 size=700x448
2026-12-02 09:16:06 UTC  READINGS  places=32 letters=62 seen_sha256=ab6d35df5402ad353fca2fe6fd5c00b5d28592a12e5780ae4fe73eeb56b42061
2026-12-02 09:17:38 UTC  CROP  P20 P20_c02.jpg scan_box=279,1366,366,1439 size=700x587
2026-12-02 09:19:46 UTC  APPLY  places=32 changed=12 page_sha256=5685ef4488cea6c1677462ebe1db9a2066bc959cc1630269db2a1dd7544b7ba2 answers_sha256=2510c04688c8bbe3c1faeb19569a2804352655ab1e5139711bd97558096b3c1a unknown_commands=0
2026-12-02 09:19:46 UTC  DONE  all conditions hold
2026-12-02 09:35:46 UTC  DONE  all conditions hold
```
