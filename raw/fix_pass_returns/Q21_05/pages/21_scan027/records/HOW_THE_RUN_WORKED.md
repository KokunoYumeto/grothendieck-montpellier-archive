# How the run worked: Q21_05_21_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_05_21_027

Page: cote 21, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 21 |
| low | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 23 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:36 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=29
2026-12-02 08:50:06 UTC  CROP  P01 P01_c01.jpg scan_box=530,85,611,172 size=652x700
2026-12-02 08:50:06 UTC  CROP  P02 P02_c01.jpg scan_box=516,193,690,290 size=700x390
2026-12-02 08:50:07 UTC  CROP  P03 P03_c01.jpg scan_box=1056,424,1206,498 size=700x345
2026-12-02 08:50:07 UTC  CROP  P04 P04_c01.jpg scan_box=1204,516,1289,578 size=700x511
2026-12-02 08:50:07 UTC  CROP  P05 P05_c01.jpg scan_box=1279,518,1406,590 size=700x397
2026-12-02 08:50:07 UTC  CROP  P06 P06_c01.jpg scan_box=509,610,840,688 size=700x165
2026-12-02 08:50:07 UTC  CROP  P10 P10_c01.jpg scan_box=582,718,707,798 size=700x448
2026-12-02 08:50:07 UTC  CROP  P12 P12_c01.jpg scan_box=361,806,531,904 size=700x404
2026-12-02 08:50:07 UTC  CROP  P13 P13_c01.jpg scan_box=702,919,882,1019 size=700x389
2026-12-02 08:50:08 UTC  CROP  P14 P14_c01.jpg scan_box=633,1026,874,1127 size=700x293
2026-12-02 08:50:08 UTC  CROP  P15 P15_c01.jpg scan_box=359,1153,428,1248 size=508x700
2026-12-02 08:50:08 UTC  CROP  P16 P16_c01.jpg scan_box=1501,1171,1604,1224 size=700x360
2026-12-02 08:50:08 UTC  CROP  P17 P17_c01.jpg scan_box=845,1223,1078,1313 size=700x270
2026-12-02 08:50:41 UTC  CROP  P18 P18_c01.jpg scan_box=970,1330,1050,1408 size=700x682
2026-12-02 08:50:41 UTC  CROP  P19 P19_c01.jpg scan_box=1119,1323,1197,1407 size=650x700
2026-12-02 08:50:41 UTC  CROP  P20 P20_c01.jpg scan_box=1052,1407,1361,1495 size=700x199
2026-12-02 08:50:41 UTC  CROP  P21 P21_c01.jpg scan_box=1476,1411,1661,1500 size=700x337
2026-12-02 08:50:42 UTC  CROP  P22 P22_c01.jpg scan_box=570,1558,632,1634 size=571x700
2026-12-02 08:50:42 UTC  CROP  P24 P24_c01.jpg scan_box=705,1748,883,1845 size=700x381
2026-12-02 08:50:42 UTC  CROP  P25 P25_c01.jpg scan_box=874,1819,1227,1899 size=700x159
2026-12-02 08:50:42 UTC  CROP  P26 P26_c01.jpg scan_box=426,1920,514,2026 size=581x700
2026-12-02 08:50:42 UTC  CROP  P27 P27_c01.jpg scan_box=1196,1916,1289,2013 size=671x700
2026-12-02 08:50:42 UTC  CROP  P28 P28_c01.jpg scan_box=696,2023,779,2106 size=700x700
2026-12-02 08:50:43 UTC  CROP  P29 P29_c01.jpg scan_box=1241,2015,1310,2098 size=582x700
2026-12-02 08:51:52 UTC  READINGS  places=25 letters=50 seen_sha256=96ff671c26bb1298103fc6be42b19746b87caaa9274266aa1a0d9dd53629bafa
2026-12-02 08:55:28 UTC  APPLY  places=25 changed=1 page_sha256=2ddb69ee69fb82b9bdb08b63748ae6e37ea80b4b83bdaef08c4f604efd2087e3 answers_sha256=2d0702731473729f986a62b32eeaec68f20d3994f514c913be9d8a9403470862 unknown_commands=0
2026-12-02 08:55:28 UTC  DONE  all conditions hold
2026-12-02 09:16:23 UTC  DONE  all conditions hold
```
