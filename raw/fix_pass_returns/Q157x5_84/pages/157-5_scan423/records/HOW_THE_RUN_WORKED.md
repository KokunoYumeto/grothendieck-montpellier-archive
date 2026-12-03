# How the run worked: Q157x5_84_157-5_423

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_84_157-5_423

Page: cote 157-5, scan 423. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:20 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=19
2026-12-03 15:29:56 UTC  CROP  P01 P01_c01.jpg scan_box=1003,91,1165,166 size=700x324
2026-12-03 15:29:56 UTC  CROP  P02 P02_c01.jpg scan_box=557,202,997,312 size=700x175
2026-12-03 15:29:57 UTC  CROP  P03 P03_c01.jpg scan_box=1101,419,1410,528 size=700x247
2026-12-03 15:29:57 UTC  CROP  P06 P06_c01.jpg scan_box=1050,728,1456,843 size=700x198
2026-12-03 15:29:58 UTC  CROP  P07 P07_c01.jpg scan_box=1316,851,1476,965 size=700x499
2026-12-03 15:29:59 UTC  CROP  P08 P08_c01.jpg scan_box=846,990,1003,1107 size=700x522 on=G02
2026-12-03 15:29:59 UTC  CROP  P09 P09_c01.jpg scan_box=798,1188,1272,1348 size=700x236
2026-12-03 15:30:00 UTC  CROP  P11 P11_c01.jpg scan_box=1171,1599,1424,1737 size=700x382
2026-12-03 15:30:00 UTC  CROP  P12 P12_c01.jpg scan_box=456,1862,829,1985 size=700x231
2026-12-03 15:30:01 UTC  CROP  P12 P12_c02.jpg scan_box=819,1787,1339,1929 size=700x191
2026-12-03 15:30:02 UTC  CROP  P13 P13_c01.jpg scan_box=1022,1862,1499,1992 size=700x191
2026-12-03 15:30:02 UTC  CROP  P14 P14_c01.jpg scan_box=251,2098,741,2212 size=700x163
2026-12-03 15:30:03 UTC  CROP  P15 P15_c01.jpg scan_box=720,2178,855,2287 size=700x565
2026-12-03 15:30:04 UTC  CROP  P17 P17_c01.jpg scan_box=1029,2174,1199,2279 size=700x432
2026-12-03 15:30:05 UTC  CROP  P18 P18_c01.jpg scan_box=1377,2158,1501,2249 size=700x514
2026-12-03 15:30:05 UTC  CROP  P19 P19_c01.jpg scan_box=1091,2243,1611,2339 size=700x129
2026-12-03 15:31:11 UTC  CROP  P14 P14_c02.jpg scan_box=246,2128,888,2253 size=700x136
2026-12-03 15:31:11 UTC  CROP  P12 P12_c03.jpg scan_box=1160,1811,1317,1873 size=700x276
2026-12-03 15:31:59 UTC  READINGS  places=15 letters=15 seen_sha256=d0bf08ea3d39a4ca52e4a6afca173f4c079d972f9a4b0bbdfd2aee3fa42da804
2026-12-03 15:34:17 UTC  APPLY  places=15 changed=11 page_sha256=d1692128afe9d98dd20aa162fa3afdef4992616e6039f092a135beea63d791f3 answers_sha256=1ca2f24adb30fecbc41387726a95594fe166162690e03fe9a26d1529b39f959a unknown_commands=0
2026-12-03 15:34:17 UTC  DONE  all conditions hold
```
