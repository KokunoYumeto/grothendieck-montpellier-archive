# How the run worked: Q157x5_39_157-5_195

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_39_157-5_195

Page: cote 157-5, scan 195. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:29 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=14
2026-12-03 15:22:21 UTC  CROP  P02 P02_c01.jpg scan_box=1087,285,1470,392 size=700x196
2026-12-03 15:22:21 UTC  CROP  P02 P02_c02.jpg scan_box=1395,254,1675,377 size=700x308
2026-12-03 15:22:21 UTC  CROP  P03 P03_c01.jpg scan_box=491,439,592,505 size=700x457
2026-12-03 15:22:22 UTC  CROP  P05 P05_c01.jpg scan_box=989,717,1447,841 size=700x190
2026-12-03 15:22:22 UTC  CROP  P05 P05_c02.jpg scan_box=272,870,655,992 size=700x223
2026-12-03 15:22:22 UTC  CROP  P06 P06_c01.jpg scan_box=499,1038,1038,1214 size=700x229
2026-12-03 15:22:22 UTC  CROP  P08 P08_c01.jpg scan_box=1315,1102,1545,1213 size=700x338 on=G02
2026-12-03 15:22:23 UTC  CROP  P11 P11_c01.jpg scan_box=1021,1655,1363,1771 size=700x237
2026-12-03 15:22:23 UTC  CROP  P12 P12_c01.jpg scan_box=304,2188,856,2312 size=700x157
2026-12-03 15:22:23 UTC  CROP  P14 P14_c01.jpg scan_box=651,2240,932,2332 size=700x229
2026-12-03 15:22:51 UTC  CROP  P06 P06_c02.jpg scan_box=1350,945,1673,1100 size=700x336
2026-12-03 15:23:25 UTC  READINGS  places=8 letters=8 seen_sha256=f11e93125b79f4d616925b4990ce7d3f321fe7c2b147702af7ea3537de6517c4
2026-12-03 15:26:24 UTC  APPLY  places=8 changed=7 page_sha256=164bd1909315458fb44cc28a4a3311bfd5b80141e833fccd4fc813dc8b2a72cd answers_sha256=81786863ec54fce503f01d858e27b4cd487bbe1ffdcbb1992fcd1de486b0072a unknown_commands=0
2026-12-03 15:26:24 UTC  DONE  all conditions hold
```
