# How the run worked: Q142s_12_142_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_12_142_093

Page: cote 142, scan 93. Written by tools/done.py from out/progress.log, 2026-12-02 16:25:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 18 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:39 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=35
2026-12-02 15:58:26 UTC  CROP  P01 P01_c01.jpg scan_box=676,71,832,155 size=700x377
2026-12-02 15:58:26 UTC  CROP  P02 P02_c01.jpg scan_box=1217,67,1668,209 size=700x220
2026-12-02 15:58:26 UTC  CROP  P03 P03_c01.jpg scan_box=1104,166,1400,262 size=700x227
2026-12-02 15:58:27 UTC  CROP  P04 P04_c01.jpg scan_box=955,259,1130,345 size=700x344
2026-12-02 15:58:27 UTC  CROP  P05 P05_c01.jpg scan_box=294,358,390,433 size=700x547
2026-12-02 15:58:27 UTC  CROP  P06 P06_c01.jpg scan_box=1336,325,1627,411 size=700x207
2026-12-02 15:58:27 UTC  CROP  P06 P06_c02.jpg scan_box=298,456,434,512 size=700x288
2026-12-02 15:58:27 UTC  CROP  P07 P07_c01.jpg scan_box=1024,440,1210,524 size=700x316
2026-12-02 15:58:28 UTC  CROP  P08 P08_c01.jpg scan_box=1406,390,1626,504 size=700x363
2026-12-02 15:58:28 UTC  CROP  P09 P09_c01.jpg scan_box=418,512,527,595 size=700x533
2026-12-02 15:58:28 UTC  CROP  P10 P10_c01.jpg scan_box=732,586,849,683 size=700x580
2026-12-02 15:58:28 UTC  CROP  P11 P11_c01.jpg scan_box=944,586,1049,669 size=700x553
2026-12-02 15:58:28 UTC  CROP  P12 P12_c01.jpg scan_box=433,691,682,782 size=700x256
2026-12-02 15:58:28 UTC  CROP  P13 P13_c01.jpg scan_box=287,876,620,971 size=700x200
2026-12-02 15:58:29 UTC  CROP  P14 P14_c01.jpg scan_box=1125,866,1265,931 size=700x325
2026-12-02 15:58:29 UTC  CROP  P15 P15_c01.jpg scan_box=1568,832,1658,924 size=685x700
2026-12-02 15:59:22 UTC  CROP  P21 P21_c01.jpg scan_box=1508,1194,1614,1269 size=700x495
2026-12-02 15:59:22 UTC  CROP  P22 P22_c01.jpg scan_box=1121,1330,1238,1455 size=655x700
2026-12-02 15:59:22 UTC  CROP  P24 P24_c01.jpg scan_box=583,1523,728,1616 size=700x449
2026-12-02 15:59:23 UTC  CROP  P27 P27_c01.jpg scan_box=462,1697,740,1800 size=700x259
2026-12-02 15:59:23 UTC  CROP  P29 P29_c01.jpg scan_box=575,1881,835,1975 size=700x253 on=G05
2026-12-02 15:59:23 UTC  CROP  P29 P29_c02.jpg scan_box=914,1842,1235,1957 size=700x251 on=G05
2026-12-02 15:59:23 UTC  CROP  P31 P31_c01.jpg scan_box=337,2094,587,2176 size=700x230
2026-12-02 15:59:23 UTC  CROP  P35 P35_c01.jpg scan_box=1089,2164,1328,2239 size=700x220
2026-12-02 15:59:23 UTC  CROP  P35 P35_c02.jpg scan_box=1247,2163,1606,2243 size=700x156
2026-12-02 15:59:24 UTC  CROP  P38 P38_c01.jpg scan_box=7,1497,491,1988 size=690x700 on=page.jpg
2026-12-02 15:59:24 UTC  CROP  P38 P38_c02.jpg scan_box=7,1816,471,2306 size=663x700 on=page.jpg
2026-12-02 16:01:38 UTC  READINGS  places=24 letters=40 seen_sha256=c4135d49c373f996f39bb2de0c4f46cae5f30102c62df949753c40d7ee12fb43
2026-12-02 16:24:12 UTC  APPLY  places=24 changed=5 page_sha256=1cc81ffe0bbbdf366a7592f6901046c6753b3c528c0d8dbca8f95e05d705a850 answers_sha256=1a83fe04aca399804529b633d3df3c766a8a65f5b5734d131b8be67e8cef38da unknown_commands=0
2026-12-02 16:24:12 UTC  DONE  all conditions hold
2026-12-02 16:25:25 UTC  DONE  all conditions hold
```
