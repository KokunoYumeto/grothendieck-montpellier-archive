# How the run worked: Q119_15_119_155

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_15_119_155

Page: cote 119, scan 155. Written by tools/done.py from out/progress.log, 2026-12-02 20:07:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:48:54 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=19
2026-12-02 19:50:36 UTC  CROP  P03 P03_c01.jpg scan_box=1165,310,1516,375 size=700x130
2026-12-02 19:50:37 UTC  CROP  P04 P04_c01.jpg scan_box=516,350,923,408 size=700x100
2026-12-02 19:50:37 UTC  CROP  P05 P05_c01.jpg scan_box=916,352,1142,405 size=700x164
2026-12-02 19:50:38 UTC  CROP  P10 P10_c01.jpg scan_box=1076,528,1232,616 size=700x395
2026-12-02 19:50:39 UTC  CROP  P11 P11_c01.jpg scan_box=1284,559,1658,647 size=700x165
2026-12-02 19:50:39 UTC  CROP  P12 P12_c01.jpg scan_box=751,631,867,703 size=700x434
2026-12-02 19:50:39 UTC  CROP  P13 P13_c01.jpg scan_box=772,711,895,806 size=700x541
2026-12-02 19:50:40 UTC  CROP  P16 P16_c01.jpg scan_box=942,924,1260,1000 size=700x167
2026-12-02 19:50:40 UTC  CROP  P16 P16_c02.jpg scan_box=1358,929,1664,1019 size=700x206
2026-12-02 19:50:41 UTC  CROP  P16 P16_c03.jpg scan_box=976,1003,1456,1098 size=700x139
2026-12-02 19:50:41 UTC  CROP  P16 P16_c04.jpg scan_box=966,1098,1422,1190 size=700x141
2026-12-02 19:50:42 UTC  CROP  P17 P17_c01.jpg scan_box=290,1182,387,1288 size=641x700
2026-12-02 19:52:04 UTC  CROP  P14 P14_c01.jpg scan_box=698,814,992,885 size=700x169
2026-12-02 19:52:05 UTC  CROP  P18 P18_c01.jpg scan_box=447,1290,740,1459 size=700x404
2026-12-02 19:52:05 UTC  CROP  P18 P18_c02.jpg scan_box=770,1463,1211,1552 size=700x141
2026-12-02 19:52:06 UTC  CROP  P19 P19_c01.jpg scan_box=985,1689,1412,1894 size=700x336
2026-12-02 19:52:07 UTC  CROP  P19 P19_c02.jpg scan_box=867,1888,1552,2034 size=700x149
2026-12-02 19:52:07 UTC  CROP  P19 P19_c03.jpg scan_box=1210,2008,1611,2310 size=700x527
2026-12-02 19:52:08 UTC  CROP  P23 P23_c01.jpg scan_box=1290,406,1655,557 size=700x290 on=G01
2026-12-02 19:52:09 UTC  CROP  P25 P25_c01.jpg scan_box=1280,1294,1661,1548 size=700x467 on=G04
2026-12-02 19:52:09 UTC  CROP  P27 P27_c01.jpg scan_box=148,2168,447,2340 size=700x403 on=G05
2026-12-02 19:53:02 UTC  CROP  P22 P22_c01.jpg scan_box=561,254,1081,332 size=700x105 on=G01
2026-12-02 19:53:03 UTC  CROP  P22 P22_c02.jpg scan_box=1028,254,1536,330 size=700x105 on=G01
2026-12-02 19:54:14 UTC  READINGS  places=21 letters=37 seen_sha256=1d6a8c2a0e2a811cd1d135712299b10bafefd7930db63f21cd5f3436953e5496
2026-12-02 20:01:13 UTC  CROP  P27 P27_c02.jpg scan_box=628,1948,993,2139 size=700x366 on=G05
2026-12-02 20:02:58 UTC  CROP  P07 P07_c01.jpg scan_box=193,374,435,553 size=700x518
2026-12-02 20:02:58 UTC  CROP  P20 P20_c01.jpg scan_box=27,497,450,756 size=700x429 on=page.jpg
2026-12-02 20:05:16 UTC  CROP  X01 X01_c01.jpg scan_box=151,497,430,681 size=700x462 on=page.jpg
2026-12-02 20:06:40 UTC  APPLY-STOPPED  rows P19 and P27 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 20:07:37 UTC  APPLY  places=21 changed=10 page_sha256=d57ea544e4dc291a79b68ee00ecba2a41575c21062e6fbb267813cbe1241be24 answers_sha256=1a3b408131c3258094cf301a61654deced38f92c6e0ac816ae440baf28d1324e unknown_commands=0
2026-12-02 20:07:37 UTC  DONE  all conditions hold
```
