# How the run worked: Q67_18_67_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_18_67_098

Page: cote 67, scan 98. Written by tools/done.py from out/progress.log, 2026-12-03 08:32:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:18:28 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=33
2026-12-03 08:19:49 UTC  CROP  P01 P01_c01.jpg scan_box=1301,168,1468,261 size=700x390
2026-12-03 08:19:49 UTC  CROP  P02 P02_c01.jpg scan_box=1730,167,1865,258 size=700x472
2026-12-03 08:19:49 UTC  CROP  P04 P04_c01.jpg scan_box=918,265,1110,349 size=700x306
2026-12-03 08:19:49 UTC  CROP  P05 P05_c01.jpg scan_box=1282,311,1552,441 size=700x337
2026-12-03 08:19:49 UTC  CROP  P08 P08_c01.jpg scan_box=424,678,597,781 size=700x417
2026-12-03 08:19:50 UTC  CROP  P11 P11_c01.jpg scan_box=1759,635,2114,744 size=700x215
2026-12-03 08:19:50 UTC  CROP  P12 P12_c01.jpg scan_box=1646,736,1769,836 size=700x569
2026-12-03 08:19:50 UTC  CROP  P13 P13_c01.jpg scan_box=253,394,325,451 size=700x554 on=G01
2026-12-03 08:19:50 UTC  CROP  P14 P14_c01.jpg scan_box=404,399,478,457 size=700x549 on=G01
2026-12-03 08:19:50 UTC  CROP  P15 P15_c01.jpg scan_box=797,882,1129,1022 size=700x295
2026-12-03 08:19:50 UTC  CROP  P15 P15_c02.jpg scan_box=1133,883,1319,977 size=700x354
2026-12-03 08:19:51 UTC  CROP  P16 P16_c01.jpg scan_box=278,905,380,1028 size=580x700
2026-12-03 08:19:51 UTC  CROP  P19 P19_c01.jpg scan_box=571,1317,951,1432 size=700x212
2026-12-03 08:19:51 UTC  CROP  P20 P20_c01.jpg scan_box=1405,1320,1572,1407 size=700x365
2026-12-03 08:19:51 UTC  CROP  P21 P21_c01.jpg scan_box=1897,1330,2058,1413 size=700x361
2026-12-03 08:19:51 UTC  CROP  P25 P25_c01.jpg scan_box=1864,1998,2147,2160 size=700x401
2026-12-03 08:19:52 UTC  CROP  P26 P26_c01.jpg scan_box=1289,2165,1560,2259 size=700x243
2026-12-03 08:19:52 UTC  CROP  P29 P29_c01.jpg scan_box=280,2304,633,2421 size=700x232
2026-12-03 08:19:52 UTC  CROP  P31 P31_c01.jpg scan_box=992,2232,1236,2342 size=700x316
2026-12-03 08:21:20 UTC  READINGS  places=18 letters=35 seen_sha256=0e0bb2315e2843d56b879a5d097495da8d7535a290dddfbfa783a305425d8216
2026-12-03 08:22:38 UTC  CROP  X01 X01_c01.jpg scan_box=1552,1406,1882,1511 size=700x223 on=G03
2026-12-03 08:22:38 UTC  CROP  X02 X02_c01.jpg scan_box=251,2546,438,2645 size=700x371 on=G05
2026-12-03 08:32:57 UTC  APPLY  places=18 changed=6 page_sha256=9634047f322547df86400a9ecd4f74d9875d05affeed0051118f578ab6885396 answers_sha256=ae09928062b7ac23d76cdfdceed14b1f435ec2af8d60efea24f31953748c3aa9 unknown_commands=0
2026-12-03 08:32:57 UTC  DONE  all conditions hold
```
