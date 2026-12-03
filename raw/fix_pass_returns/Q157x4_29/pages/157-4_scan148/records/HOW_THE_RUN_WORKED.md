# How the run worked: Q157x4_29_157-4_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_29_157-4_148

Page: cote 157-4, scan 148. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:59 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=16
2026-12-03 15:46:11 UTC  CROP  P01 P01_c01.jpg scan_box=929,154,1217,332 size=700x433
2026-12-03 15:46:11 UTC  CROP  P01 P01_c02.jpg scan_box=1175,156,1542,374 size=700x416
2026-12-03 15:46:11 UTC  CROP  P02 P02_c01.jpg scan_box=236,447,643,549 size=700x175
2026-12-03 15:46:12 UTC  CROP  P03 P03_c01.jpg scan_box=1075,499,1351,601 size=700x259
2026-12-03 15:46:12 UTC  CROP  P04 P04_c01.jpg scan_box=614,761,900,868 size=700x262
2026-12-03 15:46:12 UTC  CROP  P08 P08_c01.jpg scan_box=721,1249,939,1349 size=700x321
2026-12-03 15:46:12 UTC  CROP  P08 P08_c02.jpg scan_box=1178,1214,1442,1303 size=700x236
2026-12-03 15:46:13 UTC  CROP  P10 P10_c01.jpg scan_box=1219,1372,1603,1495 size=700x224
2026-12-03 15:46:13 UTC  CROP  P11 P11_c01.jpg scan_box=543,1622,635,1705 size=700x632
2026-12-03 15:46:13 UTC  CROP  P15 P15_c01.jpg scan_box=627,1915,910,2136 size=700x547
2026-12-03 15:46:14 UTC  CROP  P15 P15_c02.jpg scan_box=1045,1854,1294,1983 size=700x363
2026-12-03 15:46:14 UTC  CROP  P16 P16_c01.jpg scan_box=1170,2173,1348,2286 size=700x444
2026-12-03 15:46:14 UTC  CROP  P17 P17_c01.jpg scan_box=3,2041,359,2316 size=700x541 on=page.jpg
2026-12-03 15:48:01 UTC  READINGS  places=10 letters=10 seen_sha256=83aded70fa4403d510bea1a1390859bf394e3198dafeaa1b838a7634072c3919
2026-12-03 15:50:21 UTC  CROP  P09 P09_c01.jpg scan_box=428,1455,655,1596 size=700x435
2026-12-03 15:52:14 UTC  APPLY  places=10 changed=8 page_sha256=c9e1a5d91c6befd621de8fa05fc854a0cb726298fb75a540138e99a33188206a answers_sha256=244b2ba0d37d44a1520837e21d7647b329bfd581aee13aa55152b63159e7c568 unknown_commands=0
2026-12-03 15:52:14 UTC  DONE  all conditions hold
2026-12-03 15:54:20 UTC  APPLY  places=10 changed=8 page_sha256=c9e1a5d91c6befd621de8fa05fc854a0cb726298fb75a540138e99a33188206a answers_sha256=6971623e067539517eb2ddb3faa0c52dc6cddb3278dc70635f922e74de373e5b unknown_commands=0
2026-12-03 15:54:20 UTC  DONE  all conditions hold
2026-12-03 16:00:44 UTC  DONE  all conditions hold
```
