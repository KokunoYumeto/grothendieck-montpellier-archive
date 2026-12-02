# How the run worked: Q11_29_11_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_29_11_003

Page: cote 11, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 13:16:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:43 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=17
2026-12-02 12:32:34 UTC  CROP  P01 P01_c01.jpg scan_box=605,189,740,258 size=700x358
2026-12-02 12:32:34 UTC  CROP  P02 P02_c01.jpg scan_box=302,277,494,333 size=700x204
2026-12-02 12:32:34 UTC  CROP  P03 P03_c01.jpg scan_box=213,369,368,424 size=700x248
2026-12-02 12:32:34 UTC  CROP  P04 P04_c01.jpg scan_box=1406,319,1515,424 size=700x674
2026-12-02 12:32:34 UTC  CROP  P05 P05_c01.jpg scan_box=473,430,568,506 size=700x560
2026-12-02 12:32:35 UTC  CROP  P06 P06_c01.jpg scan_box=271,506,574,573 size=700x155
2026-12-02 12:32:35 UTC  CROP  P07 P07_c01.jpg scan_box=599,498,1129,562 size=700x85
2026-12-02 12:32:35 UTC  CROP  P07 P07_c02.jpg scan_box=1129,481,1639,563 size=700x113
2026-12-02 12:32:35 UTC  CROP  P09 P09_c01.jpg scan_box=1069,896,1593,983 size=700x116
2026-12-02 12:32:35 UTC  CROP  P10 P10_c01.jpg scan_box=756,981,1293,1084 size=700x134
2026-12-02 12:32:35 UTC  CROP  P11 P11_c01.jpg scan_box=808,1092,1014,1148 size=700x190
2026-12-02 12:32:36 UTC  CROP  P12 P12_c01.jpg scan_box=1374,1129,1686,1218 size=700x200
2026-12-02 12:32:36 UTC  CROP  P15 P15_c01.jpg scan_box=842,1593,1105,1685 size=700x245
2026-12-02 12:32:36 UTC  CROP  P16 P16_c01.jpg scan_box=60,1943,360,2087 size=700x336
2026-12-02 12:32:36 UTC  CROP  P17 P17_c01.jpg scan_box=765,1944,1116,2042 size=700x195
2026-12-02 12:32:36 UTC  CROP  P18 P18_c01.jpg scan_box=25,2161,73,2203 size=700x612 on=G04
2026-12-02 12:33:23 UTC  CROP  P02 P02_c02.jpg scan_box=296,264,833,344 size=700x104
2026-12-02 12:33:23 UTC  CROP  P09 P09_c02.jpg scan_box=573,725,1381,839 size=700x99
2026-12-02 12:33:23 UTC  CROP  P17 P17_c02.jpg scan_box=1019,1941,1229,2044 size=700x343
2026-12-02 12:34:25 UTC  READINGS  places=15 letters=28 seen_sha256=684111a7386d9c8664d7755157d525e3d56eb21aa493f5e791e6cffc1d399337
2026-12-02 12:36:49 UTC  CROP  P18 P18_c02.jpg scan_box=1038,879,1593,983 size=700x131 on=G02
2026-12-02 12:37:59 UTC  CROP  X01 X01_c01.jpg scan_box=402,275,636,334 size=700x176 on=G01
2026-12-02 12:39:31 UTC  APPLY  places=15 changed=10 page_sha256=550d26d4ba5a926f0fa2773fb63137bdf0bb2c6bfacface11f3d13f1f2bd6604 answers_sha256=d93b926740596cc46c638d9619a06d33d05a58d91268a45670aa4e95d347616e unknown_commands=0
2026-12-02 12:39:31 UTC  DONE  all conditions hold
2026-12-02 13:16:26 UTC  DONE  all conditions hold
```
