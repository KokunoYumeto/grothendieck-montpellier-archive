# How the run worked: Q157x3_55_157-3_273

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_55_157-3_273

Page: cote 157-3, scan 273. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:29 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=24
2026-12-03 15:50:22 UTC  CROP  P01 P01_c01.jpg scan_box=760,74,960,151 size=700x270
2026-12-03 15:50:22 UTC  CROP  P04 P04_c01.jpg scan_box=515,256,636,348 size=700x532
2026-12-03 15:50:22 UTC  CROP  P04 P04_c02.jpg scan_box=693,233,875,347 size=700x438
2026-12-03 15:50:23 UTC  CROP  P04 P04_c03.jpg scan_box=1428,199,1637,317 size=700x395
2026-12-03 15:50:23 UTC  CROP  P05 P05_c01.jpg scan_box=1432,372,1640,475 size=700x347
2026-12-03 15:50:23 UTC  CROP  P06 P06_c01.jpg scan_box=203,556,367,662 size=700x452
2026-12-03 15:50:24 UTC  CROP  P06 P06_c02.jpg scan_box=606,534,774,637 size=700x429
2026-12-03 15:50:24 UTC  CROP  P08 P08_c01.jpg scan_box=723,609,884,706 size=700x422
2026-12-03 15:50:24 UTC  CROP  P16 P16_c01.jpg scan_box=355,1329,460,1439 size=668x700
2026-12-03 15:50:24 UTC  CROP  P16 P16_c02.jpg scan_box=769,1299,998,1398 size=700x303
2026-12-03 15:50:25 UTC  CROP  P21 P21_c01.jpg scan_box=1268,1706,1521,1790 size=700x232
2026-12-03 15:50:25 UTC  CROP  P22 P22_c01.jpg scan_box=709,1849,955,1952 size=700x293
2026-12-03 15:50:25 UTC  CROP  P22 P22_c02.jpg scan_box=1271,1799,1463,1898 size=700x361
2026-12-03 15:50:26 UTC  CROP  P22 P22_c03.jpg scan_box=596,2031,845,2142 size=700x312
2026-12-03 15:50:26 UTC  CROP  P23 P23_c01.jpg scan_box=1142,2147,1410,2230 size=700x217
2026-12-03 15:50:27 UTC  CROP  P24 P24_c01.jpg scan_box=554,2230,687,2309 size=700x416
2026-12-03 15:51:22 UTC  READINGS  places=10 letters=10 seen_sha256=f323880e9438e9ec1942f8350b8736e61b7144b1fafa22b25f48af0a10d97ccc
2026-12-03 15:52:33 UTC  APPLY  places=10 changed=9 page_sha256=9fbcf4ad3a6aced3c10ae1118e8a7a02ec55384ec8b5e95cd3c68023fdc90180 answers_sha256=4910b15395d570a3045791b0d082e23ab630842eda133bee81b1b87d8f00624c unknown_commands=0
2026-12-03 15:52:33 UTC  DONE  all conditions hold
```
