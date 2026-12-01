# How the run worked: P79_09_79_163

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_09_79_163

Page: cote 79, scan 163. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 5 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:34:17 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=32
2026-12-01 18:35:46 UTC  CROP  P03 P03_c01.jpg scan_box=1021,214,1128,306 size=700x602
2026-12-01 18:35:47 UTC  CROP  P04 P04_c01.jpg scan_box=539,293,752,371 size=700x256
2026-12-01 18:35:48 UTC  CROP  P05 P05_c01.jpg scan_box=1533,318,1642,376 size=700x372
2026-12-01 18:35:48 UTC  CROP  P06 P06_c01.jpg scan_box=739,521,883,594 size=700x355
2026-12-01 18:35:49 UTC  CROP  P07 P07_c01.jpg scan_box=502,606,587,683 size=700x634
2026-12-01 18:35:50 UTC  CROP  P08 P08_c01.jpg scan_box=590,593,854,687 size=700x249
2026-12-01 18:35:51 UTC  CROP  P09 P09_c01.jpg scan_box=887,528,1197,644 size=700x262
2026-12-01 18:35:52 UTC  CROP  P11 P11_c01.jpg scan_box=742,789,948,872 size=700x282
2026-12-01 18:35:53 UTC  CROP  P12 P12_c01.jpg scan_box=290,911,432,998 size=700x429
2026-12-01 18:35:53 UTC  CROP  P13 P13_c01.jpg scan_box=593,861,796,968 size=700x369
2026-12-01 18:35:53 UTC  CROP  P14 P14_c01.jpg scan_box=401,906,991,1035 size=700x153
2026-12-01 18:35:54 UTC  CROP  P15 P15_c01.jpg scan_box=733,965,832,1032 size=700x474
2026-12-01 18:35:54 UTC  CROP  P16 P16_c01.jpg scan_box=1234,917,1588,1001 size=700x166
2026-12-01 18:35:55 UTC  CROP  P17 P17_c01.jpg scan_box=691,1076,874,1181 size=700x402
2026-12-01 18:35:55 UTC  CROP  P17 P17_c02.jpg scan_box=1361,1037,1506,1130 size=700x449
2026-12-01 18:35:56 UTC  CROP  P19 P19_c01.jpg scan_box=808,1202,987,1281 size=700x309
2026-12-01 18:35:56 UTC  CROP  P21 P21_c01.jpg scan_box=450,1288,764,1370 size=700x183
2026-12-01 18:35:57 UTC  CROP  P22 P22_c01.jpg scan_box=1193,1247,1392,1343 size=700x338
2026-12-01 18:35:57 UTC  CROP  P24 P24_c01.jpg scan_box=675,1404,778,1471 size=700x455
2026-12-01 18:35:57 UTC  CROP  P25 P25_c01.jpg scan_box=586,1469,835,1606 size=700x385
2026-12-01 18:35:58 UTC  CROP  P25 P25_c02.jpg scan_box=854,1464,1124,1552 size=700x228
2026-12-01 18:35:59 UTC  CROP  P26 P26_c01.jpg scan_box=729,1682,934,1785 size=700x352
2026-12-01 18:35:59 UTC  CROP  P27 P27_c01.jpg scan_box=426,1825,936,1984 size=700x218
2026-12-01 18:36:00 UTC  CROP  P28 P28_c01.jpg scan_box=922,1840,1018,1913 size=700x532
2026-12-01 18:36:01 UTC  CROP  P29 P29_c01.jpg scan_box=587,1943,975,2050 size=700x193
2026-12-01 18:36:01 UTC  CROP  P29 P29_c02.jpg scan_box=977,1917,1475,2031 size=700x160
2026-12-01 18:36:02 UTC  CROP  P29 P29_c03.jpg scan_box=598,2022,1013,2116 size=700x159
2026-12-01 18:36:02 UTC  CROP  P29 P29_c04.jpg scan_box=1144,2004,1443,2082 size=700x183
2026-12-01 18:36:03 UTC  CROP  P30 P30_c01.jpg scan_box=296,2145,718,2253 size=700x179
2026-12-01 18:36:03 UTC  CROP  P32 P32_c01.jpg scan_box=450,2230,791,2305 size=700x154
2026-12-01 18:36:04 UTC  CROP  P33 P33_c01.jpg scan_box=25,1920,356,2264 size=674x700
2026-12-01 18:36:55 UTC  CROP  P04 P04_c02.jpg scan_box=750,292,1418,369 size=700x81
2026-12-01 18:36:57 UTC  CROP  P14 P14_c02.jpg scan_box=472,988,635,1060 size=700x309
2026-12-01 18:37:00 UTC  CROP  P31 P31_c01.jpg scan_box=613,2138,975,2227 size=700x172
2026-12-01 18:38:38 UTC  READINGS  places=28 letters=55 seen_sha256=3c998046b19e43fa9bc1d2928aa947ad9a9bfc7a42cac8774c550c44c9f5a4e5
2026-12-01 18:39:45 UTC  CROP  P29 P29_c05.jpg scan_box=439,2017,1020,2128 size=700x134
2026-12-01 18:42:56 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-01 18:43:32 UTC  APPLY  places=28 changed=16 page_sha256=bf38b10a93811ac41172b4f556dcebfef3bbaebc27332ceb615dceea2551e0cd answers_sha256=0b598e78f7a57d46ab07a83cf96d97bf84b14cae736daa631f95fa2aef61e7e1 unknown_commands=0
2026-12-01 18:43:32 UTC  DONE  all conditions hold
```
