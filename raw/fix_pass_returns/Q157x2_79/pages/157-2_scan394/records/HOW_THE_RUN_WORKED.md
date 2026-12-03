# How the run worked: Q157x2_79_157-2_394

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_79_157-2_394

Page: cote 157-2, scan 394. Written by tools/done.py from out/progress.log, 2026-12-03 16:53:35 UTC.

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
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:45:17 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=25
2026-12-03 16:46:49 UTC  CROP  P01 P01_c01.jpg scan_box=446,216,635,318 size=700x378
2026-12-03 16:46:49 UTC  CROP  P01 P01_c02.jpg scan_box=859,175,1169,288 size=700x255
2026-12-03 16:46:49 UTC  CROP  P03 P03_c01.jpg scan_box=894,438,1328,544 size=700x171
2026-12-03 16:46:49 UTC  CROP  P06 P06_c01.jpg scan_box=1050,1006,1487,1131 size=700x200
2026-12-03 16:46:49 UTC  CROP  P08 P08_c01.jpg scan_box=1303,1083,1433,1198 size=700x619
2026-12-03 16:46:50 UTC  CROP  P09 P09_c01.jpg scan_box=275,1188,746,1320 size=700x196
2026-12-03 16:46:50 UTC  CROP  P10 P10_c01.jpg scan_box=1105,1208,1324,1335 size=700x406 on=G03
2026-12-03 16:46:50 UTC  CROP  P11 P11_c01.jpg scan_box=425,1393,789,1486 size=700x179
2026-12-03 16:46:50 UTC  CROP  P13 P13_c01.jpg scan_box=816,1548,936,1644 size=700x560
2026-12-03 16:46:51 UTC  CROP  P16 P16_c01.jpg scan_box=949,1730,1050,1824 size=700x651
2026-12-03 16:46:51 UTC  CROP  P17 P17_c01.jpg scan_box=1058,1725,1388,1813 size=700x187
2026-12-03 16:46:51 UTC  CROP  P18 P18_c01.jpg scan_box=1364,1778,1516,1880 size=700x470
2026-12-03 16:46:51 UTC  CROP  P19 P19_c01.jpg scan_box=594,1938,961,2048 size=700x210
2026-12-03 16:46:51 UTC  CROP  P24 P24_c01.jpg scan_box=1450,2085,1651,2238 size=700x533
2026-12-03 16:46:52 UTC  CROP  P25 P25_c01.jpg scan_box=664,2253,1195,2343 size=700x119
2026-12-03 16:46:52 UTC  CROP  P26 P26_c01.jpg scan_box=31,1428,455,1987 size=531x700 on=page.jpg
2026-12-03 16:48:10 UTC  CROP  P19 P19_c02.jpg scan_box=790,1898,1045,2030 size=700x362
2026-12-03 16:48:10 UTC  CROP  P05 P05_c01.jpg scan_box=1144,774,1248,854 size=700x538
2026-12-03 16:49:54 UTC  READINGS  places=15 letters=15 seen_sha256=77d4d6a7f04c6b0bb4fcab1d643448217dcc44e291f94b54046b5b4addaf89cc
2026-12-03 16:53:34 UTC  APPLY  places=15 changed=5 page_sha256=23ecad613485ef962c4eec34e7a0ecac5c124cbe971ee065b1d31082f69503de answers_sha256=8561e0bc788b0bf333eaa83ce3554d89cc24cc2a6ff933a1377c748c59dd3952 unknown_commands=0
2026-12-03 16:53:35 UTC  DONE  all conditions hold
```
