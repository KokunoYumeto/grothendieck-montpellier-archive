# How the run worked: Q113_01_113_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q113_01_113_008

Page: cote 113, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 19:56:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 15 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 23 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:44:46 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=29
2026-12-02 19:45:40 UTC  CROP  P01 P01_c01.jpg scan_box=935,90,1495,246 size=700x195
2026-12-02 19:45:41 UTC  CROP  P03 P03_c01.jpg scan_box=1400,535,1942,659 size=700x160 on=G02
2026-12-02 19:45:41 UTC  CROP  P06 P06_c01.jpg scan_box=817,976,975,1088 size=700x496
2026-12-02 19:45:42 UTC  CROP  P08 P08_c01.jpg scan_box=839,1153,1131,1257 size=700x249
2026-12-02 19:45:42 UTC  CROP  P09 P09_c01.jpg scan_box=1157,1168,1279,1249 size=700x465
2026-12-02 19:45:42 UTC  CROP  P10 P10_c01.jpg scan_box=1764,1144,1913,1245 size=700x474
2026-12-02 19:45:43 UTC  CROP  P11 P11_c01.jpg scan_box=821,1250,1140,1363 size=700x248
2026-12-02 19:45:43 UTC  CROP  P12 P12_c01.jpg scan_box=1157,1246,1264,1345 size=700x648
2026-12-02 19:45:43 UTC  CROP  P13 P13_c01.jpg scan_box=1764,1244,1897,1329 size=700x447
2026-12-02 19:45:44 UTC  CROP  P14 P14_c01.jpg scan_box=744,1393,876,1530 size=674x700
2026-12-02 19:45:44 UTC  CROP  P15 P15_c01.jpg scan_box=1004,1381,1182,1527 size=700x574
2026-12-02 19:45:45 UTC  CROP  P17 P17_c01.jpg scan_box=1671,1370,1889,1515 size=700x466
2026-12-02 19:45:45 UTC  CROP  P18 P18_c01.jpg scan_box=723,1555,937,1676 size=700x396
2026-12-02 19:45:45 UTC  CROP  P19 P19_c01.jpg scan_box=1360,1531,1514,1626 size=700x432
2026-12-02 19:45:46 UTC  CROP  P20 P20_c01.jpg scan_box=779,1729,1783,1882 size=700x107
2026-12-02 19:45:46 UTC  CROP  P20 P20_c02.jpg scan_box=1262,1895,1583,2159 size=700x576
2026-12-02 19:45:47 UTC  CROP  P21 P21_c01.jpg scan_box=973,2213,1140,2320 size=700x449
2026-12-02 19:45:48 UTC  CROP  P22 P22_c01.jpg scan_box=791,2300,987,2437 size=700x489
2026-12-02 19:45:48 UTC  CROP  P22 P22_c02.jpg scan_box=1770,2410,2142,2553 size=700x269
2026-12-02 19:45:49 UTC  CROP  P23 P23_c01.jpg scan_box=173,2566,511,2754 size=700x389
2026-12-02 19:45:49 UTC  CROP  P24 P24_c01.jpg scan_box=226,2648,513,2775 size=700x310
2026-12-02 19:45:50 UTC  CROP  P24 P24_c02.jpg scan_box=982,2593,1443,2715 size=700x185
2026-12-02 19:45:50 UTC  CROP  P25 P25_c01.jpg scan_box=626,2745,911,2862 size=700x287
2026-12-02 19:45:51 UTC  CROP  P26 P26_c01.jpg scan_box=927,2763,1070,2853 size=700x441
2026-12-02 19:45:51 UTC  CROP  P27 P27_c01.jpg scan_box=1339,2742,1435,2825 size=700x605
2026-12-02 19:45:52 UTC  CROP  P28 P28_c01.jpg scan_box=767,2838,1006,2935 size=700x284
2026-12-02 19:45:52 UTC  CROP  P29 P29_c01.jpg scan_box=1841,2802,1988,2900 size=700x467
2026-12-02 19:45:53 UTC  CROP  P31 P31_c01.jpg scan_box=63,1300,695,1523 size=700x247 on=G03
2026-12-02 19:45:53 UTC  CROP  P32 P32_c01.jpg scan_box=1957,2542,2209,2668 size=700x350 on=G05
2026-12-02 19:45:53 UTC  CROP  P33 P33_c01.jpg scan_box=1671,2668,2199,2744 size=700x101 on=G05
2026-12-02 19:46:45 UTC  CROP  X01 X01_c01.jpg scan_box=1205,2197,1495,2306 size=700x263 on=G05
2026-12-02 19:46:46 UTC  CROP  X02 X02_c01.jpg scan_box=616,401,773,501 size=700x446 on=G01
2026-12-02 19:47:26 UTC  READINGS  places=27 letters=50 seen_sha256=ba81f19703eec842c1cdf4026f14d4923bb3a0b205169d8ab5f29f27f5a5dff6
2026-12-02 19:48:26 UTC  CROP-REFUSED  P33 used=32 cap=32
2026-12-02 19:49:56 UTC  APPLY  places=27 changed=18 page_sha256=e2652073ac67d2be6a55ae21d1e0f047230c924b1fdeded5a9f7c43c7e11fe67 answers_sha256=6300ba820f369778416148d6c4217e6db79daf1a1abea1abfa06006e5628d650 unknown_commands=0
2026-12-02 19:49:56 UTC  DONE  all conditions hold
2026-12-02 19:56:43 UTC  DONE  all conditions hold
```
