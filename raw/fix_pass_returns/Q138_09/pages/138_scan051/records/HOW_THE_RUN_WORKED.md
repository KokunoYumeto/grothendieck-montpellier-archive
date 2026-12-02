# How the run worked: Q138_09_138_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_09_138_051

Page: cote 138, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 13:52:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:26:01 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=19
2026-12-02 13:27:57 UTC  CROP  P01 P01_c01.jpg scan_box=324,34,464,149 size=700x575
2026-12-02 13:27:57 UTC  CROP  P02 P02_c01.jpg scan_box=1046,43,1280,114 size=700x212
2026-12-02 13:27:57 UTC  CROP  P02 P02_c02.jpg scan_box=346,148,462,264 size=700x700
2026-12-02 13:27:58 UTC  CROP  P03 P03_c01.jpg scan_box=1019,115,1445,185 size=700x115
2026-12-02 13:27:58 UTC  CROP  P04 P04_c01.jpg scan_box=919,174,1128,236 size=700x208
2026-12-02 13:27:58 UTC  CROP  P06 P06_c01.jpg scan_box=609,457,1050,554 size=700x154
2026-12-02 13:27:58 UTC  CROP  P07 P07_c01.jpg scan_box=501,573,625,640 size=700x378
2026-12-02 13:27:58 UTC  CROP  P07 P07_c02.jpg scan_box=980,571,1136,641 size=700x314
2026-12-02 13:27:58 UTC  CROP  P08 P08_c01.jpg scan_box=1172,577,1236,626 size=700x536
2026-12-02 13:27:59 UTC  CROP  P09 P09_c01.jpg scan_box=1164,621,1384,682 size=700x194
2026-12-02 13:27:59 UTC  CROP  P10 P10_c01.jpg scan_box=240,840,509,899 size=700x154
2026-12-02 13:27:59 UTC  CROP  P11 P11_c01.jpg scan_box=1015,803,1387,912 size=700x205
2026-12-02 13:27:59 UTC  CROP  P11 P11_c02.jpg scan_box=505,1027,808,1091 size=700x148
2026-12-02 13:27:59 UTC  CROP  P13 P13_c01.jpg scan_box=443,1322,785,1418 size=700x196
2026-12-02 13:27:59 UTC  CROP  P14 P14_c01.jpg scan_box=1024,1249,1102,1304 size=700x494
2026-12-02 13:28:00 UTC  CROP  P15 P15_c01.jpg scan_box=1160,1222,1715,1367 size=700x183 on=page.jpg
2026-12-02 13:28:00 UTC  CROP  P16 P16_c01.jpg scan_box=1011,1707,1301,1792 size=700x205
2026-12-02 13:28:00 UTC  CROP  P17 P17_c01.jpg scan_box=455,1713,722,1851 size=700x362
2026-12-02 13:28:00 UTC  CROP  P17 P17_c02.jpg scan_box=262,1838,622,1964 size=700x245
2026-12-02 13:28:00 UTC  CROP  P18 P18_c01.jpg scan_box=970,1823,1187,1969 size=700x471
2026-12-02 13:28:00 UTC  CROP  P18 P18_c02.jpg scan_box=1373,1815,1676,2000 size=700x427 on=page.jpg
2026-12-02 13:28:00 UTC  CROP  P19 P19_c01.jpg scan_box=916,1956,1381,2134 size=700x268 on=page.jpg
2026-12-02 13:29:51 UTC  CROP  P18 P18_c03.jpg scan_box=822,1823,887,1914 size=500x700
2026-12-02 13:29:51 UTC  CROP  P19 P19_c02.jpg scan_box=952,2051,1039,2118 size=700x539 on=page.jpg
2026-12-02 13:30:39 UTC  READINGS  places=18 letters=36 seen_sha256=b9da20733d8b09c9c7b9422b523410405444c23c64e2ef9994a6517f98cece11
2026-12-02 13:32:07 UTC  CROP  P11 P11_c03.jpg scan_box=1126,811,1208,894 size=692x700
2026-12-02 13:32:07 UTC  CROP  P19 P19_c03.jpg scan_box=1225,1830,1411,1977 size=700x553 on=G06
2026-12-02 13:34:05 UTC  APPLY  places=18 changed=10 page_sha256=0992a8eb3b7c106904f3cd7c4a7c84296ea3462334dd01012b987d05bb69e299 answers_sha256=fc1b2c6352707724aa7216009459f86c62e9c50991cfc501782e8555c453b4ce unknown_commands=0
2026-12-02 13:34:05 UTC  DONE  all conditions hold
2026-12-02 13:52:32 UTC  DONE  all conditions hold
```
