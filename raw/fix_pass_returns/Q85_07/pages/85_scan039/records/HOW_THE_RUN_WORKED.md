# How the run worked: Q85_07_85_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_07_85_039

Page: cote 85, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 10:03:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:49:58 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=52
2026-12-02 09:51:00 UTC  CROP  P01 P01_c01.jpg scan_box=222,47,525,134 size=700x201
2026-12-02 09:51:00 UTC  CROP  P05 P05_c01.jpg scan_box=349,281,440,337 size=700x431
2026-12-02 09:51:00 UTC  CROP  P07 P07_c01.jpg scan_box=463,337,560,396 size=700x426
2026-12-02 09:51:00 UTC  CROP  P08 P08_c01.jpg scan_box=375,396,461,451 size=700x448
2026-12-02 09:51:00 UTC  CROP  P09 P09_c01.jpg scan_box=418,396,739,463 size=700x146
2026-12-02 09:51:01 UTC  CROP  P10 P10_c01.jpg scan_box=1004,396,1110,458 size=700x409
2026-12-02 09:51:01 UTC  CROP  P12 P12_c01.jpg scan_box=1354,398,1471,467 size=700x413
2026-12-02 09:51:01 UTC  CROP  P15 P15_c01.jpg scan_box=407,699,832,786 size=700x143
2026-12-02 09:51:01 UTC  CROP  P16 P16_c01.jpg scan_box=414,551,641,628 size=700x237
2026-12-02 09:51:01 UTC  CROP  P21 P21_c01.jpg scan_box=276,761,538,827 size=700x176
2026-12-02 09:51:01 UTC  CROP  P23 P23_c01.jpg scan_box=660,901,786,972 size=700x394
2026-12-02 09:51:01 UTC  CROP  P26 P26_c01.jpg scan_box=801,979,873,1024 size=700x437
2026-12-02 09:51:02 UTC  CROP  P27 P27_c01.jpg scan_box=873,968,993,1036 size=700x397
2026-12-02 09:51:02 UTC  CROP  P31 P31_c01.jpg scan_box=335,1468,652,1548 size=700x177
2026-12-02 09:51:02 UTC  CROP  P31 P31_c02.jpg scan_box=1202,1459,1488,1547 size=700x215
2026-12-02 09:51:02 UTC  CROP  P39 P39_c01.jpg scan_box=742,2057,978,2148 size=700x270
2026-12-02 09:51:02 UTC  CROP  P41 P41_c01.jpg scan_box=1374,2160,1459,2211 size=700x420
2026-12-02 09:51:02 UTC  CROP  P42 P42_c01.jpg scan_box=1462,2151,1543,2204 size=700x458
2026-12-02 09:51:02 UTC  CROP  P43 P43_c01.jpg scan_box=336,2201,834,2250 size=700x69
2026-12-02 09:51:02 UTC  CROP  P45 P45_c01.jpg scan_box=1294,2203,1657,2269 size=700x127
2026-12-02 09:51:03 UTC  CROP  P46 P46_c01.jpg scan_box=342,2255,638,2301 size=700x109
2026-12-02 09:51:03 UTC  CROP  P49 P49_c01.jpg scan_box=1398,2256,1656,2314 size=700x157
2026-12-02 09:51:03 UTC  CROP  P50 P50_c01.jpg scan_box=346,2301,647,2344 size=700x100
2026-12-02 09:51:03 UTC  CROP  P52 P52_c01.jpg scan_box=1171,2295,1407,2347 size=700x154
2026-12-02 09:51:57 UTC  CROP  P16 P16_c02.jpg scan_box=1194,638,1340,726 size=700x422
2026-12-02 09:51:57 UTC  CROP  P15 P15_c02.jpg scan_box=1013,489,1213,546 size=700x200
2026-12-02 09:52:35 UTC  READINGS  places=23 letters=46 seen_sha256=3bbcf457ce6129c93a54e8f222fbd9cb3ec4ae8bf98720f1f989a6a9812088a5
2026-12-02 09:54:31 UTC  CROP  X02 X02_c01.jpg scan_box=1387,298,1489,359 size=700x419 on=G01
2026-12-02 09:56:02 UTC  APPLY  places=23 changed=4 page_sha256=b09925536b8d954a0663b7b93851d89063aa48635a9bc5ef515cfeadb688be1e answers_sha256=e0d8be00e03a671b471eb621238731f4e8f6ebb9f1e30b40ce4102b38e4f8565 unknown_commands=0
2026-12-02 09:56:02 UTC  DONE  all conditions hold
2026-12-02 10:03:19 UTC  DONE  all conditions hold
```
