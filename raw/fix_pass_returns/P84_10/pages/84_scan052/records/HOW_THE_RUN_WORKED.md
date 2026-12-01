# How the run worked: P84_10_84_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_10_84_052

Page: cote 84, scan 52. Written by tools/done.py from out/progress.log, 2026-12-01 18:44:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 18:38:32 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=12
2026-12-01 18:39:40 UTC  CROP  P01 P01_c01.jpg scan_box=842,110,1057,209 size=700x322
2026-12-01 18:39:41 UTC  CROP  P01 P01_c02.jpg scan_box=1323,202,1568,311 size=700x311
2026-12-01 18:39:41 UTC  CROP  P02 P02_c01.jpg scan_box=750,344,977,433 size=700x274
2026-12-01 18:39:42 UTC  CROP  P03 P03_c01.jpg scan_box=1069,440,1354,529 size=700x219
2026-12-01 18:39:43 UTC  CROP  P04 P04_c01.jpg scan_box=1017,616,1255,773 size=700x462
2026-12-01 18:39:43 UTC  CROP  P05 P05_c01.jpg scan_box=513,810,893,919 size=700x201
2026-12-01 18:39:44 UTC  CROP  P06 P06_c01.jpg scan_box=709,957,867,1033 size=700x337
2026-12-01 18:39:44 UTC  CROP  P07 P07_c01.jpg scan_box=828,1072,1028,1183 size=700x388
2026-12-01 18:39:44 UTC  CROP  P08 P08_c01.jpg scan_box=812,1448,1093,1528 size=700x199
2026-12-01 18:39:45 UTC  CROP  P11 P11_c01.jpg scan_box=608,1740,1049,1828 size=700x140
2026-12-01 18:39:45 UTC  CROP  P11 P11_c02.jpg scan_box=1028,1849,1304,1958 size=700x276
2026-12-01 18:39:46 UTC  CROP  P12 P12_c01.jpg scan_box=1129,2120,1412,2212 size=700x228
2026-12-01 18:39:46 UTC  CROP  P14 P14_c01.jpg scan_box=20,408,316,1013 size=342x700
2026-12-01 18:39:46 UTC  CROP  P15 P15_c01.jpg scan_box=607,2003,1217,2132 size=700x148 on=G05
2026-12-01 18:41:10 UTC  CROP  P15 P15_c02.jpg scan_box=1233,1930,1624,2095 size=700x295 on=G05
2026-12-01 18:41:57 UTC  READINGS  places=12 letters=24 seen_sha256=0962ad067e119588be04bca4cfb10aa3b1128eb9cc4dbffc2cf3badf49745639
2026-12-01 18:42:52 UTC  CROP  P04 P04_c02.jpg scan_box=766,637,1008,746 size=700x315
2026-12-01 18:44:41 UTC  APPLY  places=12 changed=11 page_sha256=29c65349c50aef1356b06117544af948093f4b7b3263be171440c8260eabf98a answers_sha256=7578ffe1190fb52ee6d79ca3942abc331fc26591164d8b585f19750ed6990253 unknown_commands=0
2026-12-01 18:44:41 UTC  DONE  all conditions hold
```
