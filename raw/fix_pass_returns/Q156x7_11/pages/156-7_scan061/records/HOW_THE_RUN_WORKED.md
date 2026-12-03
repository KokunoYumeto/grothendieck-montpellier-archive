# How the run worked: Q156x7_11_156-7_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_11_156-7_061

Page: cote 156-7, scan 61. Written by tools/done.py from out/progress.log, 2026-12-03 11:58:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:53:25 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=18
2026-12-03 11:54:18 UTC  CROP  P03 P03_c01.jpg scan_box=597,496,940,588 size=700x188
2026-12-03 11:54:18 UTC  CROP  P04 P04_c01.jpg scan_box=932,557,1058,637 size=700x444
2026-12-03 11:54:18 UTC  CROP  P05 P05_c01.jpg scan_box=288,789,664,881 size=700x171
2026-12-03 11:54:18 UTC  CROP  P06 P06_c01.jpg scan_box=1181,747,1501,863 size=700x254
2026-12-03 11:54:18 UTC  CROP  P08 P08_c01.jpg scan_box=708,1112,1001,1210 size=700x234
2026-12-03 11:54:18 UTC  CROP  P11 P11_c01.jpg scan_box=291,1303,685,1402 size=700x176
2026-12-03 11:54:19 UTC  CROP  P12 P12_c01.jpg scan_box=475,1377,803,1470 size=700x198
2026-12-03 11:54:19 UTC  CROP  P13 P13_c01.jpg scan_box=289,1447,576,1539 size=700x224 on=G03
2026-12-03 11:54:19 UTC  CROP  P14 P14_c01.jpg scan_box=944,1668,1051,1709 size=700x268
2026-12-03 11:54:19 UTC  CROP  P15 P15_c01.jpg scan_box=418,1722,574,1794 size=700x323
2026-12-03 11:54:19 UTC  CROP  P16 P16_c01.jpg scan_box=952,1675,1484,1780 size=700x138
2026-12-03 11:54:19 UTC  CROP  P17 P17_c01.jpg scan_box=591,2017,872,2111 size=700x234
2026-12-03 11:54:19 UTC  CROP  P18 P18_c01.jpg scan_box=676,2212,873,2307 size=700x338
2026-12-03 11:54:20 UTC  CROP  P19 P19_c01.jpg scan_box=7,1402,415,2192 size=362x700 on=page.jpg
2026-12-03 11:54:20 UTC  CROP  P19 P19_c02.jpg scan_box=239,1199,638,1757 size=501x700 on=page.jpg
2026-12-03 11:56:03 UTC  READINGS  places=18 letters=35 seen_sha256=710b368feb18cee1c8c2f6139aef05156c20aa92b1ed3e3cc6fa781d96c0d2d1
2026-12-03 11:57:24 UTC  CROP  P19 P19_c03.jpg scan_box=430,1207,738,1622 size=520x700 on=page.jpg
2026-12-03 11:57:25 UTC  CROP  P12 P12_c02.jpg scan_box=336,1404,807,1490 size=700x128
2026-12-03 11:57:25 UTC  CROP  P13 P13_c02.jpg scan_box=338,1506,575,1557 size=700x151 on=G03
2026-12-03 11:58:27 UTC  APPLY  places=18 changed=6 page_sha256=226b7dce7325a2db1408cca1929f1a6ea6a21371f5f52be887f3d6c741c646e4 answers_sha256=78d50d4f9ec38dc71faaa1e7d3cd9c9b9aa2660b9300976f73da35cbd0232b0e unknown_commands=0
2026-12-03 11:58:27 UTC  DONE  all conditions hold
```
