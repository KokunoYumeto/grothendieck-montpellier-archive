# How the run worked: Q157x4_28_157-4_141

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_28_157-4_141

Page: cote 157-4, scan 141. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:18 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=18
2026-12-03 15:51:33 UTC  CROP  P02 P02_c01.jpg scan_box=1206,211,1677,343 size=700x196 on=page.jpg
2026-12-03 15:51:33 UTC  CROP  P05 P05_c01.jpg scan_box=1425,552,1667,645 size=700x269
2026-12-03 15:51:33 UTC  CROP  P06 P06_c01.jpg scan_box=571,902,658,979 size=700x620
2026-12-03 15:51:34 UTC  CROP  P06 P06_c02.jpg scan_box=215,887,378,977 size=700x387
2026-12-03 15:51:34 UTC  CROP  P07 P07_c01.jpg scan_box=173,1118,408,1224 size=700x316
2026-12-03 15:51:34 UTC  CROP  P07 P07_c02.jpg scan_box=675,1096,1016,1197 size=700x207
2026-12-03 15:51:34 UTC  CROP  P08 P08_c01.jpg scan_box=551,1196,921,1344 size=700x280
2026-12-03 15:51:35 UTC  CROP  P08 P08_c02.jpg scan_box=1119,1324,1449,1446 size=700x259
2026-12-03 15:51:35 UTC  CROP  P09 P09_c01.jpg scan_box=225,1596,743,1750 size=700x208
2026-12-03 15:51:35 UTC  CROP  P10 P10_c01.jpg scan_box=604,1666,797,1731 size=700x236
2026-12-03 15:51:35 UTC  CROP  P12 P12_c01.jpg scan_box=820,1816,1089,1931 size=700x299
2026-12-03 15:51:36 UTC  CROP  P13 P13_c01.jpg scan_box=1073,1893,1648,2044 size=700x184
2026-12-03 15:51:36 UTC  CROP  P14 P14_c01.jpg scan_box=672,2169,963,2242 size=700x176
2026-12-03 15:51:36 UTC  CROP  P15 P15_c01.jpg scan_box=1023,2227,1221,2325 size=700x346
2026-12-03 15:53:47 UTC  CROP  P08 P08_c03.jpg scan_box=459,1348,816,1454 size=700x208
2026-12-03 15:54:23 UTC  READINGS  places=11 letters=11 seen_sha256=d2690e51f6f4bd70c15a54232301b1c19323679c1b7aeaa2b89c80351237aa09
2026-12-03 15:56:24 UTC  CROP  X01 X01_c01.jpg scan_box=1034,1847,1080,1905 size=555x700 on=G04
2026-12-03 15:58:49 UTC  APPLY  places=11 changed=10 page_sha256=dca5622dbd945d9cf459a32365f4e4ac4f7345e3aa6d43fc37535fdd4f0b1124 answers_sha256=5442315e8ce10e2e97249b996ba9bd100a1e586a3bc4220db104d7d046f9a247 unknown_commands=0
2026-12-03 15:58:50 UTC  DONE  all conditions hold
```
