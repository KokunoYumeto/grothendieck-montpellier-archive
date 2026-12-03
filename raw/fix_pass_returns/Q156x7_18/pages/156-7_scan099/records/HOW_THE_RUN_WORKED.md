# How the run worked: Q156x7_18_156-7_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_18_156-7_099

Page: cote 156-7, scan 99. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:34:17 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=20
2026-12-03 14:36:20 UTC  CROP  P01 P01_c01.jpg scan_box=254,226,452,327 size=700x357
2026-12-03 14:36:20 UTC  CROP  P02 P02_c01.jpg scan_box=449,331,810,473 size=700x275
2026-12-03 14:36:20 UTC  CROP  P02 P02_c02.jpg scan_box=705,303,1108,446 size=700x248
2026-12-03 14:36:20 UTC  CROP  P04 P04_c01.jpg scan_box=904,522,1176,617 size=700x244
2026-12-03 14:36:20 UTC  CROP  P05 P05_c01.jpg scan_box=1211,588,1500,686 size=700x237
2026-12-03 14:36:21 UTC  CROP  P06 P06_c01.jpg scan_box=388,757,546,831 size=700x328
2026-12-03 14:36:21 UTC  CROP  P08 P08_c01.jpg scan_box=687,970,952,1103 size=700x351
2026-12-03 14:36:21 UTC  CROP  P09 P09_c01.jpg scan_box=1184,1222,1387,1325 size=700x355
2026-12-03 14:36:21 UTC  CROP  P10 P10_c01.jpg scan_box=1394,1199,1598,1322 size=700x422
2026-12-03 14:36:21 UTC  CROP  P11 P11_c01.jpg scan_box=962,1316,1397,1446 size=700x209
2026-12-03 14:36:22 UTC  CROP  P12 P12_c01.jpg scan_box=374,1527,886,1656 size=700x176
2026-12-03 14:36:22 UTC  CROP  P13 P13_c01.jpg scan_box=1171,1406,1607,1567 size=700x258
2026-12-03 14:36:22 UTC  CROP  P14 P14_c01.jpg scan_box=861,1732,1238,1851 size=700x221
2026-12-03 14:36:22 UTC  CROP  P15 P15_c01.jpg scan_box=618,1918,1132,2039 size=700x165 on=G04
2026-12-03 14:36:22 UTC  CROP  P16 P16_c01.jpg scan_box=469,2148,754,2236 size=700x216
2026-12-03 14:36:22 UTC  CROP  P17 P17_c01.jpg scan_box=295,2226,698,2305 size=700x137
2026-12-03 14:36:22 UTC  CROP  P18 P18_c01.jpg scan_box=875,2198,1203,2271 size=700x156
2026-12-03 14:36:23 UTC  CROP  P19 P19_c01.jpg scan_box=727,2236,815,2304 size=700x541
2026-12-03 14:36:23 UTC  CROP  P20 P20_c01.jpg scan_box=786,2249,1256,2342 size=700x139
2026-12-03 14:39:01 UTC  READINGS  places=17 letters=34 seen_sha256=291c72db560e557d9bccb3591f299958a3bcd10c0be2d4361afa3ba6c07e1f9a
2026-12-03 14:40:50 UTC  CROP  P14 P14_c02.jpg scan_box=1191,1716,1590,1850 size=700x235
2026-12-03 14:40:50 UTC  CROP  X01 X01_c01.jpg scan_box=1134,1568,1467,1693 size=700x263 on=G03
2026-12-03 14:45:22 UTC  APPLY  places=17 changed=12 page_sha256=efe696d5f42895d9ad6dacbdade58d0e5bb4fe74ff1e6aa329d64745ef28c335 answers_sha256=57da991807fd61813670b1645abd4357cc0f40062cb1293ecd90c0b978bd88ed unknown_commands=0
2026-12-03 14:45:22 UTC  DONE  all conditions hold
```
