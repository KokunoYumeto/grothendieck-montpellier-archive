# How the run worked: Q33_04_33_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_04_33_064

Page: cote 33, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:26:12 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=18
2026-12-02 11:27:34 UTC  CROP  P01 P01_c01.jpg scan_box=492,192,773,284 size=700x229
2026-12-02 11:27:34 UTC  CROP  P01 P01_c02.jpg scan_box=1094,186,1372,292 size=700x267
2026-12-02 11:27:35 UTC  CROP  P03 P03_c01.jpg scan_box=438,532,645,653 size=700x409
2026-12-02 11:27:35 UTC  CROP  P04 P04_c01.jpg scan_box=944,530,1149,637 size=700x365
2026-12-02 11:27:35 UTC  CROP  P07 P07_c01.jpg scan_box=545,867,669,954 size=700x491
2026-12-02 11:27:35 UTC  CROP  P08 P08_c01.jpg scan_box=846,872,934,951 size=700x628
2026-12-02 11:27:35 UTC  CROP  P09 P09_c01.jpg scan_box=1022,828,1609,944 size=700x138
2026-12-02 11:27:36 UTC  CROP  P10 P10_c01.jpg scan_box=1014,930,1610,1046 size=700x136 on=G03
2026-12-02 11:27:36 UTC  CROP  P11 P11_c01.jpg scan_box=945,1069,1675,1189 size=700x115
2026-12-02 11:27:36 UTC  CROP  P13 P13_c01.jpg scan_box=676,1326,930,1446 size=700x331
2026-12-02 11:27:36 UTC  CROP  P14 P14_c01.jpg scan_box=406,1448,566,1526 size=700x341
2026-12-02 11:27:36 UTC  CROP  P15 P15_c01.jpg scan_box=1088,1420,1218,1514 size=700x506 on=G04
2026-12-02 11:27:37 UTC  CROP  P16 P16_c01.jpg scan_box=1371,1561,1564,1681 size=700x435
2026-12-02 11:27:37 UTC  CROP  P17 P17_c01.jpg scan_box=290,1801,621,1923 size=700x258 on=page.jpg
2026-12-02 11:27:37 UTC  CROP  P18 P18_c01.jpg scan_box=1494,1777,1636,1895 size=700x582 on=page.jpg
2026-12-02 11:27:37 UTC  CROP  P19 P19_c01.jpg scan_box=41,963,261,1093 size=700x414 on=G03
2026-12-02 11:28:45 UTC  CROP  P18 P18_c02.jpg scan_box=251,1899,637,2044 size=700x263 on=page.jpg
2026-12-02 11:29:46 UTC  READINGS  places=15 letters=29 seen_sha256=fa4469e3954bf8003399ecdb0dc06ec7fd7af064ca4c78cf5ddd561465dcb604
2026-12-02 11:30:53 UTC  CROP  X01 X01_c01.jpg scan_box=859,378,973,467 size=700x546 on=G01
2026-12-02 11:34:00 UTC  APPLY  places=15 changed=10 page_sha256=7caa300d4b2c8a9e59eaa3bed16e38257aed2aef84826338b74bdd2c5060fdc4 answers_sha256=2b07dd79e996d8fd56a4a3e9024e74b5f680f1d929ae10007e855ef3432e4c89 unknown_commands=0
2026-12-02 11:34:00 UTC  DONE  all conditions hold
2026-12-02 12:10:42 UTC  DONE  all conditions hold
```
