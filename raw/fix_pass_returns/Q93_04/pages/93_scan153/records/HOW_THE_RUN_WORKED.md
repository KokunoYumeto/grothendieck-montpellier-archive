# How the run worked: Q93_04_93_153

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_04_93_153

Page: cote 93, scan 153. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:05 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=18
2026-12-02 09:04:46 UTC  CROP  P01 P01_c01.jpg scan_box=1043,63,1213,147 size=700x346
2026-12-02 09:04:46 UTC  CROP  P01 P01_c02.jpg scan_box=1352,67,1452,141 size=700x518
2026-12-02 09:04:47 UTC  CROP  P02 P02_c01.jpg scan_box=1253,230,1497,313 size=700x238
2026-12-02 09:04:47 UTC  CROP  P02 P02_c02.jpg scan_box=565,248,655,341 size=677x700
2026-12-02 09:04:47 UTC  CROP  P03 P03_c01.jpg scan_box=591,388,790,484 size=700x338
2026-12-02 09:04:47 UTC  CROP  P03 P03_c02.jpg scan_box=827,390,1115,481 size=700x221
2026-12-02 09:04:47 UTC  CROP  P04 P04_c01.jpg scan_box=447,774,520,835 size=700x585
2026-12-02 09:04:47 UTC  CROP  P05 P05_c01.jpg scan_box=327,854,412,918 size=700x527
2026-12-02 09:04:48 UTC  CROP  P07 P07_c01.jpg scan_box=893,894,1039,994 size=700x479
2026-12-02 09:04:48 UTC  CROP  P08 P08_c01.jpg scan_box=1390,889,1665,992 size=700x262
2026-12-02 09:04:48 UTC  CROP  P09 P09_c01.jpg scan_box=971,1112,1050,1191 size=700x700
2026-12-02 09:04:48 UTC  CROP  P10 P10_c01.jpg scan_box=314,1229,464,1352 size=700x574
2026-12-02 09:04:48 UTC  CROP  P11 P11_c01.jpg scan_box=887,1211,1036,1306 size=700x446
2026-12-02 09:04:49 UTC  CROP  P12 P12_c01.jpg scan_box=1380,1211,1598,1301 size=700x289
2026-12-02 09:04:49 UTC  CROP  P13 P13_c01.jpg scan_box=334,1427,605,1528 size=700x261
2026-12-02 09:04:49 UTC  CROP  P15 P15_c01.jpg scan_box=1258,1792,1637,1894 size=700x188
2026-12-02 09:04:49 UTC  CROP  P16 P16_c01.jpg scan_box=900,1919,1196,2017 size=700x232
2026-12-02 09:04:49 UTC  CROP  P17 P17_c01.jpg scan_box=991,2016,1247,2088 size=700x197
2026-12-02 09:04:50 UTC  CROP  P18 P18_c01.jpg scan_box=1349,1999,1669,2121 size=700x267
2026-12-02 09:04:50 UTC  CROP  P20 P20_c01.jpg scan_box=19,1433,271,1709 size=639x700 on=G04
2026-12-02 09:06:46 UTC  READINGS  places=17 letters=33 seen_sha256=cf9d896aae646b543971188211d6118cc0be3effe3fa1841e9f15c087c476d0a
2026-12-02 09:08:31 UTC  CROP  P03 P03_c03.jpg scan_box=1101,383,1213,477 size=700x588
2026-12-02 09:08:31 UTC  CROP  P16 P16_c02.jpg scan_box=1100,1922,1188,2002 size=700x636
2026-12-02 09:10:34 UTC  APPLY  places=17 changed=7 page_sha256=ba5961e608004b31b667ff4a553f2a5001205d477378f901c60d35e92c516d97 answers_sha256=6bb5e89ddfa0c9b02d058f85ea9bae6839a04f1eedac3253c82aabad62b4e216 unknown_commands=0
2026-12-02 09:10:34 UTC  DONE  all conditions hold
2026-12-02 09:47:18 UTC  DONE  all conditions hold
```
