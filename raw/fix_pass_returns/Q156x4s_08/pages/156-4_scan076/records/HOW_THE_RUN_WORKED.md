# How the run worked: Q156x4s_08_156-4_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_08_156-4_076

Page: cote 156-4, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 4 |
| low | 5 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:06:30 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=19
2026-12-02 16:21:49 UTC  CROP  P01 P01_c01.jpg scan_box=403,160,558,236 size=700x343
2026-12-02 16:21:49 UTC  CROP  P02 P02_c01.jpg scan_box=959,189,1331,281 size=700x173
2026-12-02 16:21:49 UTC  CROP  P03 P03_c01.jpg scan_box=247,302,477,361 size=700x180
2026-12-02 16:21:49 UTC  CROP  P04 P04_c01.jpg scan_box=872,278,1084,359 size=700x267
2026-12-02 16:21:49 UTC  CROP  P05 P05_c01.jpg scan_box=1137,285,1220,354 size=700x582
2026-12-02 16:21:49 UTC  CROP  P06 P06_c01.jpg scan_box=685,369,884,472 size=700x362
2026-12-02 16:21:50 UTC  CROP  P07 P07_c01.jpg scan_box=1036,393,1204,478 size=700x354
2026-12-02 16:21:50 UTC  CROP  P08 P08_c01.jpg scan_box=1129,452,1654,556 size=700x139
2026-12-02 16:21:50 UTC  CROP  P09 P09_c01.jpg scan_box=1243,552,1408,623 size=700x301
2026-12-02 16:21:50 UTC  CROP  P10 P10_c01.jpg scan_box=839,833,934,909 size=700x560 on=G02
2026-12-02 16:21:50 UTC  CROP  P11 P11_c01.jpg scan_box=1050,804,1202,891 size=700x401
2026-12-02 16:21:50 UTC  CROP  P12 P12_c01.jpg scan_box=224,935,529,1029 size=700x216
2026-12-02 16:21:50 UTC  CROP  P13 P13_c01.jpg scan_box=224,996,306,1067 size=700x606
2026-12-02 16:21:51 UTC  CROP  P14 P14_c01.jpg scan_box=410,993,557,1062 size=700x329
2026-12-02 16:21:51 UTC  CROP  P15 P15_c01.jpg scan_box=405,1027,764,1148 size=700x236
2026-12-02 16:21:51 UTC  CROP  P16 P16_c01.jpg scan_box=420,1192,897,1299 size=700x157
2026-12-02 16:21:51 UTC  CROP  P17 P17_c01.jpg scan_box=667,1511,903,1665 size=700x457
2026-12-02 16:21:51 UTC  CROP  P18 P18_c01.jpg scan_box=1349,1812,1604,1913 size=700x277
2026-12-02 16:21:51 UTC  CROP  P19 P19_c01.jpg scan_box=1091,1887,1316,1947 size=700x187
2026-12-02 16:21:52 UTC  CROP  P20 P20_c01.jpg scan_box=30,962,336,1116 size=700x352
2026-12-02 16:22:46 UTC  CROP  P13 P13_c02.jpg scan_box=203,909,706,1069 size=700x223 on=page.jpg
2026-12-02 16:23:27 UTC  READINGS  places=20 letters=34 seen_sha256=3f3277c26c4539df7b4fd6be0297f1fbc1f21c323afb277999d756c6705eefbd
2026-12-02 16:23:51 UTC  CROP  P01 P01_c02.jpg scan_box=939,102,1051,183 size=700x506
2026-12-02 16:26:58 UTC  APPLY  places=20 changed=10 page_sha256=a8d58b2ab0cfec054aa8d6ce238c6528eb1ef0919020a14fe954fc5ac79d7890 answers_sha256=6ccdfa25c4e5976e5df6499f0d568a6665c561240402d55451ee300bb82a77b8 unknown_commands=0
2026-12-02 16:26:58 UTC  DONE  all conditions hold
2026-12-02 16:27:48 UTC  DONE  all conditions hold
```
