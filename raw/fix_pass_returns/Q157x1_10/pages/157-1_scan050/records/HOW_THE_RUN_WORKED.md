# How the run worked: Q157x1_10_157-1_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_10_157-1_050

Page: cote 157-1, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:16:25 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=25
2026-12-03 16:18:25 UTC  CROP  P01 P01_c01.jpg scan_box=1485,77,1640,148 size=700x321
2026-12-03 16:18:25 UTC  CROP  P02 P02_c01.jpg scan_box=493,116,920,210 size=700x154
2026-12-03 16:18:25 UTC  CROP  P03 P03_c01.jpg scan_box=216,216,344,293 size=700x421
2026-12-03 16:18:25 UTC  CROP  P08 P08_c01.jpg scan_box=701,634,906,713 size=700x270
2026-12-03 16:18:25 UTC  CROP  P10 P10_c01.jpg scan_box=1201,1083,1564,1209 size=700x243
2026-12-03 16:18:26 UTC  CROP  P11 P11_c01.jpg scan_box=940,1639,1103,1725 size=700x369
2026-12-03 16:18:26 UTC  CROP  P12 P12_c01.jpg scan_box=888,1770,1058,1844 size=700x305
2026-12-03 16:18:26 UTC  CROP  P13 P13_c01.jpg scan_box=1018,1754,1407,1850 size=700x173
2026-12-03 16:18:26 UTC  CROP  P15 P15_c01.jpg scan_box=897,1820,1120,1893 size=700x229
2026-12-03 16:18:26 UTC  CROP  P16 P16_c01.jpg scan_box=1096,1788,1317,1862 size=700x234
2026-12-03 16:18:26 UTC  CROP  P18 P18_c01.jpg scan_box=429,1921,757,2032 size=700x237
2026-12-03 16:18:27 UTC  CROP  P21 P21_c01.jpg scan_box=402,2204,545,2304 size=700x490
2026-12-03 16:18:27 UTC  CROP  P22 P22_c01.jpg scan_box=969,2185,1171,2265 size=700x277
2026-12-03 16:18:27 UTC  CROP  P23 P23_c01.jpg scan_box=1177,2188,1314,2289 size=700x516
2026-12-03 16:18:27 UTC  CROP  P25 P25_c01.jpg scan_box=1136,2259,1331,2344 size=700x305
2026-12-03 16:18:27 UTC  CROP  P19 P19_c01.jpg scan_box=689,1987,920,2082 size=700x288 on=G04
2026-12-03 16:18:28 UTC  CROP  X01 X01_c01.jpg scan_box=338,392,432,449 size=700x424 on=G01
2026-12-03 16:21:04 UTC  CROP  P13 P13_c02.jpg scan_box=1030,1786,1255,1850 size=700x199
2026-12-03 16:21:46 UTC  READINGS  places=15 letters=15 seen_sha256=d044e8b92d5851b0f99a41da18b2eaa7cabc9254255a2875cc00cbbd6892675a
2026-12-03 16:24:07 UTC  CROP  X02 X02_c01.jpg scan_box=613,2206,723,2286 size=700x509 on=G04
2026-12-03 16:25:40 UTC  APPLY  places=15 changed=16 page_sha256=50b48a7c0dd557722b595aa6185b53f63013028af98b5c082f9386291f4a77d6 answers_sha256=f96f79ff6070321bb83bb261c81193fadc7b89af175e5248ba177768b88d09ae unknown_commands=0
2026-12-03 16:25:40 UTC  DONE  all conditions hold
2026-12-03 16:31:33 UTC  DONE  all conditions hold
```
