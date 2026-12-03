# How the run worked: Q156x7_18_156-7_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_18_156-7_095

Page: cote 156-7, scan 95. Written by tools/done.py from out/progress.log, 2026-12-03 14:14:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: P07 (none (G03 x1.00)).

## The log

```
2026-12-03 14:08:31 UTC  PLACES  places=13 pictures=6 his=1 placed_by_map=15
2026-12-03 14:09:42 UTC  CROP  P01 P01_c01.jpg scan_box=242,45,551,157 size=700x254
2026-12-03 14:09:42 UTC  CROP  P02 P02_c01.jpg scan_box=1514,66,1660,125 size=700x283
2026-12-03 14:09:42 UTC  CROP  P04 P04_c01.jpg scan_box=1062,320,1197,391 size=700x368
2026-12-03 14:09:42 UTC  CROP  P06 P06_c01.jpg scan_box=1431,415,1524,507 size=700x692
2026-12-03 14:09:42 UTC  CROP  P06 P06_c02.jpg scan_box=808,414,1044,553 size=700x412
2026-12-03 14:09:43 UTC  CROP  P08 P08_c01.jpg scan_box=952,708,1201,832 size=700x349
2026-12-03 14:09:43 UTC  CROP  P08 P08_c02.jpg scan_box=584,752,668,843 size=646x700
2026-12-03 14:09:43 UTC  CROP  P10 P10_c01.jpg scan_box=626,1560,781,1669 size=700x492
2026-12-03 14:09:43 UTC  CROP  P11 P11_c01.jpg scan_box=486,1827,567,1923 size=591x700
2026-12-03 14:09:43 UTC  CROP  P12 P12_c01.jpg scan_box=284,1978,743,2096 size=700x180
2026-12-03 14:09:43 UTC  CROP  P13 P13_c01.jpg scan_box=698,2058,931,2139 size=700x243
2026-12-03 14:09:44 UTC  CROP  P14 P14_c01.jpg scan_box=774,2121,1556,2221 size=700x90
2026-12-03 14:09:44 UTC  CROP  P15 P15_c01.jpg scan_box=493,2231,689,2349 size=700x421
2026-12-03 14:09:44 UTC  CROP  P15 P15_c02.jpg scan_box=893,2234,1113,2351 size=700x372
2026-12-03 14:09:44 UTC  CROP  P16 P16_c01.jpg scan_box=38,1972,396,2335 size=690x700 on=G06
2026-12-03 14:11:15 UTC  READINGS  places=13 letters=24 seen_sha256=cc1209329c7abf17d35d11836a7c4ad53493de1171c214b0737f3191882d15f8
2026-12-03 14:12:18 UTC  CROP  P15 P15_c03.jpg scan_box=1441,2207,1558,2309 size=700x610
2026-12-03 14:14:07 UTC  APPLY  places=13 changed=7 page_sha256=15505cafe68be8eb4002cd536744832566a92131e5cdd4bf0d133ee089dd8e19 answers_sha256=41ef05a95748c84f79284ec991cfa9e7f69d1d46f9236798aa74c04326f9e2cb unknown_commands=0
2026-12-03 14:14:07 UTC  DONE  all conditions hold
```
