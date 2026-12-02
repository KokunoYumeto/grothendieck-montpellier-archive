# How the run worked: Q80_12_80_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_12_80_070

Page: cote 80, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:02:12 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=26
2026-12-02 13:03:43 UTC  CROP  P02 P02_c01.jpg scan_box=441,115,748,214 size=700x226
2026-12-02 13:03:43 UTC  CROP  P03 P03_c01.jpg scan_box=652,119,747,194 size=700x553
2026-12-02 13:03:44 UTC  CROP  P05 P05_c01.jpg scan_box=429,63,540,169 size=700x668
2026-12-02 13:03:44 UTC  CROP  P07 P07_c01.jpg scan_box=315,133,460,270 size=700x661 on=page.jpg
2026-12-02 13:03:45 UTC  CROP  P09 P09_c01.jpg scan_box=456,169,561,245 size=700x507
2026-12-02 13:03:45 UTC  CROP  P12 P12_c01.jpg scan_box=384,246,590,333 size=700x296
2026-12-02 13:03:45 UTC  CROP  P13 P13_c01.jpg scan_box=520,254,589,321 size=700x680
2026-12-02 13:03:46 UTC  CROP  P14 P14_c01.jpg scan_box=1148,32,1295,119 size=700x414
2026-12-02 13:03:46 UTC  CROP  P14 P14_c02.jpg scan_box=1367,33,1620,126 size=700x257
2026-12-02 13:03:46 UTC  CROP  P16 P16_c01.jpg scan_box=838,209,1073,288 size=700x235
2026-12-02 13:03:47 UTC  CROP  P18 P18_c01.jpg scan_box=978,273,1120,379 size=700x523
2026-12-02 13:03:47 UTC  CROP  P21 P21_c01.jpg scan_box=1413,398,1509,469 size=700x518 on=G01
2026-12-02 13:03:47 UTC  CROP  P29 P29_c01.jpg scan_box=211,725,278,818 size=504x700
2026-12-02 13:03:48 UTC  CROP  P30 P30_c01.jpg scan_box=287,722,465,809 size=700x342
2026-12-02 13:03:48 UTC  CROP  P35 P35_c01.jpg scan_box=1341,767,1603,899 size=700x353
2026-12-02 13:03:48 UTC  CROP  P36 P36_c01.jpg scan_box=1091,865,1185,946 size=700x603
2026-12-02 13:03:48 UTC  CROP  P37 P37_c01.jpg scan_box=1387,879,1652,978 size=700x262
2026-12-02 13:03:49 UTC  CROP  P39 P39_c01.jpg scan_box=920,1005,1079,1076 size=700x313
2026-12-02 13:03:49 UTC  CROP  P39 P39_c02.jpg scan_box=1069,1000,1307,1067 size=700x197
2026-12-02 13:05:52 UTC  READINGS  places=16 letters=30 seen_sha256=9014cc8cd4f40abe7b4a845927ad559e98cf6ef95cb80bdca2346076370af5ec
2026-12-02 13:08:52 UTC  APPLY  places=16 changed=5 page_sha256=cc950f30af8e83fc8380172ea4683fac4d04113e8f7ab64fe06976d311476251 answers_sha256=9e31e23a1bd1e2a73826b27a02fd210db7a85b4a181bbcd9ae0e0d3a90605c82 unknown_commands=0
2026-12-02 13:08:52 UTC  DONE  all conditions hold
2026-12-02 13:29:29 UTC  DONE  all conditions hold
```
