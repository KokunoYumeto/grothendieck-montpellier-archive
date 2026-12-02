# How the run worked: P79_32_79_281

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_32_79_281

Page: cote 79, scan 281. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:15 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=21
2026-12-01 18:42:51 UTC  CROP  P01 P01_c01.jpg scan_box=320,101,780,203 size=700x155
2026-12-01 18:42:52 UTC  CROP  P01 P01_c02.jpg scan_box=1027,82,1602,310 size=700x278
2026-12-01 18:42:54 UTC  CROP  P01 P01_c03.jpg scan_box=320,284,784,523 size=700x361
2026-12-01 18:42:57 UTC  CROP  P02 P02_c01.jpg scan_box=268,617,510,726 size=700x315
2026-12-01 18:42:59 UTC  CROP  P03 P03_c01.jpg scan_box=1097,743,1381,827 size=700x207
2026-12-01 18:43:02 UTC  CROP  P05 P05_c01.jpg scan_box=1131,828,1358,901 size=700x225
2026-12-01 18:43:04 UTC  CROP  P06 P06_c01.jpg scan_box=135,717,703,1093 size=700x463 on=page.jpg
2026-12-01 18:43:05 UTC  CROP  P08 P08_c01.jpg scan_box=1281,956,1582,1028 size=700x167
2026-12-01 18:43:07 UTC  CROP  P09 P09_c01.jpg scan_box=857,1084,1133,1238 size=700x391
2026-12-01 18:43:08 UTC  CROP  P10 P10_c01.jpg scan_box=1066,1239,1248,1322 size=700x319
2026-12-01 18:43:09 UTC  CROP  P12 P12_c01.jpg scan_box=770,1354,1039,1461 size=700x278
2026-12-01 18:43:10 UTC  CROP  P13 P13_c01.jpg scan_box=124,1431,531,1570 size=700x239
2026-12-01 18:43:10 UTC  CROP  P13 P13_c02.jpg scan_box=744,1406,1019,1510 size=700x265
2026-12-01 18:43:11 UTC  CROP  P14 P14_c01.jpg scan_box=1077,1316,1406,1502 size=700x396
2026-12-01 18:43:13 UTC  CROP  P17 P17_c01.jpg scan_box=1331,1635,1586,1733 size=700x269
2026-12-01 18:43:14 UTC  CROP  P18 P18_c01.jpg scan_box=298,1785,846,1892 size=700x137
2026-12-01 18:43:15 UTC  CROP  P19 P19_c01.jpg scan_box=318,1844,797,1954 size=700x161
2026-12-01 18:43:15 UTC  CROP  P20 P20_c01.jpg scan_box=829,1797,1340,1979 size=700x249
2026-12-01 18:43:16 UTC  CROP  P21 P21_c01.jpg scan_box=423,2024,784,2179 size=700x301
2026-12-01 18:43:16 UTC  CROP  P21 P21_c02.jpg scan_box=904,1995,1443,2150 size=700x201
2026-12-01 18:43:16 UTC  CROP  P21 P21_c03.jpg scan_box=911,2158,1284,2283 size=700x235
2026-12-01 18:43:17 UTC  CROP  P21 P21_c04.jpg scan_box=213,2260,652,2355 size=700x151
2026-12-02 07:58:56 UTC  READINGS  places=18 letters=36 seen_sha256=0644ff48512ed418a3df1b353ee940fec73f410a976cf14261532f68466049dc
2026-12-02 07:59:35 UTC  CROP  P01 P01_c04.jpg scan_box=489,104,578,193 size=700x700
2026-12-02 07:59:35 UTC  CROP  P21 P21_c05.jpg scan_box=1370,2163,1519,2235 size=700x338
2026-12-02 08:02:47 UTC  APPLY  places=18 changed=4 page_sha256=9a33120ea2ed74b07872ac55c5a02168a69e6e88267a09cc353a21ecc7b11048 answers_sha256=953c3da61aa54bfc7772130cde0acf171272396f28730d8b2f18cd7cf73a9238 unknown_commands=0
2026-12-02 08:02:47 UTC  DONE  all conditions hold
2026-12-02 08:31:36 UTC  DONE  all conditions hold
```
