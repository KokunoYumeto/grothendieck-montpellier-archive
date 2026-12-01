# How the run worked: FIXA15_43_184

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA15_43_184

Page: cote 43, scan 184. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:54:31 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=18
2026-12-01 10:54:48 UTC  CROP  P01 P01_c01.jpg scan_box=183,68,497,144 size=700x169
2026-12-01 10:54:48 UTC  CROP  P02 P02_c01.jpg scan_box=773,72,918,177 size=700x507
2026-12-01 10:54:48 UTC  CROP  P02 P02_c02.jpg scan_box=1134,83,1249,171 size=700x536
2026-12-01 10:54:48 UTC  CROP  P03 P03_c01.jpg scan_box=62,174,244,258 size=700x323
2026-12-01 10:54:48 UTC  CROP  P03 P03_c02.jpg scan_box=238,176,680,255 size=700x125
2026-12-01 10:54:48 UTC  CROP  P04 P04_c01.jpg scan_box=1125,231,1498,317 size=700x161
2026-12-01 10:54:59 UTC  CROP  P05 P05_c01.jpg scan_box=666,308,999,401 size=700x195
2026-12-01 10:54:59 UTC  CROP  P05 P05_c02.jpg scan_box=972,316,1348,412 size=700x179
2026-12-01 10:54:59 UTC  CROP  P06 P06_c01.jpg scan_box=1355,335,1502,436 size=700x481
2026-12-01 10:54:59 UTC  CROP  P07 P07_c01.jpg scan_box=199,379,306,487 size=694x700
2026-12-01 10:54:59 UTC  CROP  P11 P11_c01.jpg scan_box=1249,469,1568,606 size=700x301
2026-12-01 10:54:59 UTC  CROP  P12 P12_c01.jpg scan_box=201,1574,448,1651 size=700x218
2026-12-01 10:55:09 UTC  CROP  P12 P12_c02.jpg scan_box=161,935,425,1018 size=700x220 on=G02
2026-12-01 10:55:09 UTC  CROP  P12 P12_c03.jpg scan_box=417,846,740,950 size=700x225 on=G02
2026-12-01 10:55:09 UTC  CROP  P12 P12_c04.jpg scan_box=436,981,665,1098 size=700x358 on=G02
2026-12-01 10:55:09 UTC  CROP  P13 P13_c01.jpg scan_box=199,1272,340,1379 size=700x531
2026-12-01 10:55:09 UTC  CROP  P13 P13_c02.jpg scan_box=210,1470,362,1578 size=700x497
2026-12-01 10:55:10 UTC  CROP  P19 P19_c01.jpg scan_box=1415,1292,1660,1550 size=665x700 on=G03
2026-12-01 10:55:17 UTC  CROP  P08 P08_c01.jpg scan_box=426,442,541,499 size=700x347
2026-12-01 10:55:17 UTC  CROP  P09 P09_c01.jpg scan_box=208,502,388,556 size=700x210
2026-12-01 10:55:18 UTC  CROP  P10 P10_c01.jpg scan_box=210,552,848,647 size=700x104
2026-12-01 10:55:18 UTC  CROP  P15 P15_c01.jpg scan_box=1069,1451,1434,1539 size=700x169
2026-12-01 10:55:18 UTC  CROP  P16 P16_c01.jpg scan_box=1065,1684,1257,1765 size=700x295
2026-12-01 10:55:18 UTC  CROP  P18 P18_c01.jpg scan_box=193,1693,587,1786 size=700x165
2026-12-01 10:55:53 UTC  READINGS  places=19 letters=38 seen_sha256=cf0bf3d99007f31af2e9476e6fe675a2c5dfdc9403ec8a4769149fe842793ccf
2026-12-01 10:56:14 UTC  CROP  P15 P15_c02.jpg scan_box=1085,1470,1425,1527 size=700x117
2026-12-01 10:56:14 UTC  CROP  P19 P19_c02.jpg scan_box=1422,1405,1655,1547 size=700x427 on=G03
2026-12-01 10:56:14 UTC  CROP  P03 P03_c03.jpg scan_box=72,192,191,245 size=700x312
2026-12-01 10:56:14 UTC  CROP  P05 P05_c03.jpg scan_box=918,317,1094,398 size=700x322
2026-12-01 10:56:14 UTC  CROP  P02 P02_c03.jpg scan_box=1295,92,1392,187 size=700x686
2026-12-01 10:57:07 UTC  APPLY  places=19 changed=12 page_sha256=9678106a11f7980c8dea03967211fb194ab1992c7ff042c7ab05964675862e04 answers_sha256=818f1ad64ec6e1eb7f68101b651e6ad5fe7d3d2728878b60a7d30c6ea5128b2e unknown_commands=0
2026-12-01 10:57:15 UTC  DONE  all conditions hold
2026-12-01 11:20:11 UTC  DONE  all conditions hold
```
