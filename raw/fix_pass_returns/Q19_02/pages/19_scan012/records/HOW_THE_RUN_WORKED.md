# How the run worked: Q19_02_19_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_02_19_012

Page: cote 19, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 10:21:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 3 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 10:08:44 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=29
2026-12-02 10:10:32 UTC  CROP  P01 P01_c01.jpg scan_box=343,102,550,289 size=700x632
2026-12-02 10:10:33 UTC  CROP  P01 P01_c02.jpg scan_box=595,89,1042,280 size=700x299
2026-12-02 10:10:33 UTC  CROP  P06 P06_c01.jpg scan_box=304,476,490,601 size=700x470
2026-12-02 10:10:33 UTC  CROP  P07 P07_c01.jpg scan_box=1310,414,1616,505 size=700x208
2026-12-02 10:10:33 UTC  CROP  P10 P10_c01.jpg scan_box=1067,540,1186,622 size=700x482
2026-12-02 10:10:33 UTC  CROP  P14 P14_c01.jpg scan_box=987,807,1109,892 size=700x488
2026-12-02 10:10:33 UTC  CROP  P15 P15_c01.jpg scan_box=1105,796,1200,898 size=652x700
2026-12-02 10:10:33 UTC  CROP  P16 P16_c01.jpg scan_box=247,913,605,1038 size=700x244
2026-12-02 10:10:34 UTC  CROP  P18 P18_c01.jpg scan_box=1426,870,1622,975 size=700x375
2026-12-02 10:10:34 UTC  CROP  P19 P19_c01.jpg scan_box=877,997,982,1074 size=700x513
2026-12-02 10:10:34 UTC  CROP  P22 P22_c01.jpg scan_box=630,1130,783,1210 size=700x366
2026-12-02 10:10:34 UTC  CROP  P23 P23_c01.jpg scan_box=461,1326,777,1422 size=700x213
2026-12-02 10:10:34 UTC  CROP  P23 P23_c02.jpg scan_box=745,1296,1153,1407 size=700x190
2026-12-02 10:10:34 UTC  CROP  P27 P27_c01.jpg scan_box=1252,1434,1427,1507 size=700x292
2026-12-02 10:10:35 UTC  CROP  P28 P28_c01.jpg scan_box=1538,1423,1649,1498 size=700x473
2026-12-02 10:10:35 UTC  CROP  P29 P29_c01.jpg scan_box=784,1534,884,1601 size=700x469
2026-12-02 10:13:11 UTC  READINGS  places=17 letters=34 seen_sha256=f7e81a0fe50e1eb34c56f481bb165e4dd2ccf89f1784a5ab1dc0717f4fa8059f
2026-12-02 10:15:06 UTC  CROP  P23 P23_c03.jpg scan_box=826,1301,915,1378 size=700x606
2026-12-02 10:15:06 UTC  CROP  P07 P07_c02.jpg scan_box=1268,432,1433,503 size=700x301
2026-12-02 10:17:18 UTC  APPLY  places=17 changed=7 page_sha256=eb5b643ab20fa284fe98c01dcf704e721b9d6c63413f0a1b8f71cdad785544a9 answers_sha256=af78aabf7ff292291e9122e373bcb411f73c465969fd765e358e827805446392 unknown_commands=0
2026-12-02 10:17:18 UTC  DONE  all conditions hold
2026-12-02 10:20:28 UTC  DONE  all conditions hold
2026-12-02 10:21:06 UTC  DONE  all conditions hold
```
