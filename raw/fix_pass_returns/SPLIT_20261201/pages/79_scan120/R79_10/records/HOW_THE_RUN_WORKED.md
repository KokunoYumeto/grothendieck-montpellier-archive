# How the run worked: R79_10_79_120

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R79_10_79_120

Page: cote 79, scan 120. Written by tools/done.py from out/progress.log, 2026-12-01 18:07:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:56:46 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=15
2026-12-01 17:57:56 UTC  CROP  P02 P02_c01.jpg scan_box=1061,48,1314,115 size=700x185
2026-12-01 17:57:57 UTC  CROP  P03 P03_c01.jpg scan_box=680,286,765,347 size=700x502
2026-12-01 17:57:59 UTC  CROP  P09 P09_c01.jpg scan_box=1323,462,1553,514 size=700x158
2026-12-01 17:57:59 UTC  CROP  P11 P11_c01.jpg scan_box=931,533,1039,600 size=700x434
2026-12-01 17:58:00 UTC  CROP  P16 P16_c01.jpg scan_box=1376,737,1480,816 size=700x532
2026-12-01 17:58:00 UTC  CROP  P19 P19_c01.jpg scan_box=519,1002,703,1131 size=700x491
2026-12-01 17:58:01 UTC  CROP  P23 P23_c01.jpg scan_box=310,1121,657,1224 size=700x208
2026-12-01 17:58:01 UTC  CROP  P24 P24_c01.jpg scan_box=420,1228,596,1306 size=700x310
2026-12-01 17:58:02 UTC  CROP  P25 P25_c01.jpg scan_box=1044,1170,1203,1258 size=700x387
2026-12-01 17:58:03 UTC  CROP  P32 P32_c01.jpg scan_box=745,1769,948,1833 size=700x221
2026-12-01 17:58:04 UTC  CROP  P34 P34_c01.jpg scan_box=779,1991,984,2077 size=700x294
2026-12-01 17:58:05 UTC  CROP  P34 P34_c02.jpg scan_box=1336,1972,1428,2118 size=441x700
2026-12-01 17:58:48 UTC  CROP  P34 P34_c03.jpg scan_box=720,2184,1151,2312 size=700x208 on=page.jpg
2026-12-01 17:59:08 UTC  READINGS  places=11 letters=22 seen_sha256=47db2e8c8abba0f14edbf06e92f94e40ba2eccafbc004534a91195bc1b66ad41
2026-12-01 18:00:35 UTC  APPLY  places=11 changed=3 page_sha256=400e1edfea2b892485be9e0f393c21dd68beb56f2fcf7b69abeedf6ed297b0d0 answers_sha256=9a3088fdff96a1e32440ae7011b1cdf9acc86e69bc85528e6f51429d8e217a4e unknown_commands=0
2026-12-01 18:00:36 UTC  DONE  all conditions hold
2026-12-01 18:07:49 UTC  DONE  all conditions hold
```
