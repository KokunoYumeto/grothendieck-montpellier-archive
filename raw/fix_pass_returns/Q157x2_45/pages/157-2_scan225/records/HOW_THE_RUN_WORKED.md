# How the run worked: Q157x2_45_157-2_225

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_45_157-2_225

Page: cote 157-2, scan 225. Written by tools/done.py from out/progress.log, 2026-12-03 18:26:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:17:30 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=25
2026-12-03 18:18:59 UTC  CROP  P03 P03_c01.jpg scan_box=628,257,951,344 size=700x189
2026-12-03 18:18:59 UTC  CROP  P09 P09_c01.jpg scan_box=345,1157,546,1237 size=700x279
2026-12-03 18:18:59 UTC  CROP  P13 P13_c01.jpg scan_box=261,1475,477,1554 size=700x256 on=G03
2026-12-03 18:18:59 UTC  CROP  P16 P16_c01.jpg scan_box=967,1701,1132,1764 size=700x267
2026-12-03 18:18:59 UTC  CROP  P17 P17_c01.jpg scan_box=633,1933,779,2011 size=700x374
2026-12-03 18:18:59 UTC  CROP  P18 P18_c01.jpg scan_box=275,2013,665,2097 size=700x151
2026-12-03 18:19:00 UTC  CROP  P19 P19_c01.jpg scan_box=940,1987,1108,2061 size=700x308
2026-12-03 18:19:00 UTC  CROP  P22 P22_c01.jpg scan_box=1548,2078,1627,2122 size=700x390
2026-12-03 18:19:00 UTC  CROP  P25 P25_c01.jpg scan_box=1094,2278,1300,2347 size=700x234
2026-12-03 18:19:00 UTC  CROP  P26 P26_c01.jpg scan_box=3,991,323,1215 size=700x490 on=page.jpg
2026-12-03 18:19:00 UTC  CROP  P26 P26_c02.jpg scan_box=0,1091,406,1426 size=700x578 on=page.jpg
2026-12-03 18:19:01 UTC  CROP  P27 P27_c01.jpg scan_box=7,2051,422,2334 size=700x477 on=page.jpg
2026-12-03 18:19:01 UTC  CROP  P27 P27_c02.jpg scan_box=338,1884,777,2195 size=700x496 on=page.jpg
2026-12-03 18:21:20 UTC  READINGS  places=11 letters=11 seen_sha256=b5c9b241ecb179fef5773b2111364ffe58020efff50f099ffe422819383bc95a
2026-12-03 18:25:00 UTC  CROP  X01 X01_c01.jpg scan_box=1296,1771,1384,1828 size=700x453 on=G05
2026-12-03 18:25:01 UTC  CROP  X02 X02_c01.jpg scan_box=269,2175,565,2256 size=700x192 on=G05
2026-12-03 18:26:30 UTC  APPLY  places=11 changed=9 page_sha256=0ca01e383285a64ef2fce8f689608d38ec9580171d83c6a7523f7cfccc6ce38e answers_sha256=43ae685bc32b0da53e41e9600069ccc59b07efd318c9e2055ae02fc5500dc8ef unknown_commands=0
2026-12-03 18:26:30 UTC  DONE  all conditions hold
```
