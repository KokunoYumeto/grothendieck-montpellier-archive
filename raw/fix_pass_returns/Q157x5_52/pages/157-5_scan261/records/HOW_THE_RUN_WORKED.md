# How the run worked: Q157x5_52_157-5_261

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_52_157-5_261

Page: cote 157-5, scan 261. Written by tools/done.py from out/progress.log, 2026-12-03 16:14:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: X01 (none (G02 x0.70)), X02 (none (G02 x0.70)).

## The log

```
2026-12-03 15:44:22 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=33
2026-12-03 15:46:10 UTC  CROP  P01 P01_c01.jpg scan_box=793,68,1013,275 size=700x659
2026-12-03 15:46:11 UTC  CROP  P02 P02_c01.jpg scan_box=219,206,357,272 size=700x335
2026-12-03 15:46:11 UTC  CROP  P03 P03_c01.jpg scan_box=389,307,640,431 size=700x346
2026-12-03 15:46:11 UTC  CROP  P05 P05_c01.jpg scan_box=1237,366,1341,462 size=700x646
2026-12-03 15:46:11 UTC  CROP  P06 P06_c01.jpg scan_box=673,457,997,548 size=700x197
2026-12-03 15:46:12 UTC  CROP  P07 P07_c01.jpg scan_box=1300,432,1425,531 size=700x554
2026-12-03 15:46:12 UTC  CROP  P08 P08_c01.jpg scan_box=689,544,871,661 size=700x450
2026-12-03 15:46:12 UTC  CROP  P13 P13_c01.jpg scan_box=1073,694,1187,816 size=654x700
2026-12-03 15:46:12 UTC  CROP  P15 P15_c01.jpg scan_box=422,1026,565,1139 size=700x553 on=G03
2026-12-03 15:46:13 UTC  CROP  P17 P17_c01.jpg scan_box=607,1174,896,1311 size=700x332
2026-12-03 15:46:13 UTC  CROP  P17 P17_c02.jpg scan_box=932,1146,1360,1280 size=700x219
2026-12-03 15:46:13 UTC  CROP  P23 P23_c01.jpg scan_box=1032,1574,1201,1665 size=700x377
2026-12-03 15:46:14 UTC  CROP  P25 P25_c01.jpg scan_box=694,1864,898,1969 size=700x360
2026-12-03 15:46:14 UTC  CROP  P27 P27_c01.jpg scan_box=375,2024,496,2114 size=700x521
2026-12-03 15:46:14 UTC  CROP  P29 P29_c01.jpg scan_box=1233,1984,1464,2060 size=700x230
2026-12-03 15:46:14 UTC  CROP  P30 P30_c01.jpg scan_box=505,2069,664,2161 size=700x405
2026-12-03 15:46:15 UTC  CROP  P31 P31_c01.jpg scan_box=256,2184,379,2288 size=700x592
2026-12-03 15:46:15 UTC  CROP  P34 P34_c01.jpg scan_box=11,679,471,1198 size=620x700 on=page.jpg
2026-12-03 15:46:15 UTC  CROP  P34 P34_c02.jpg scan_box=7,1254,519,1814 size=640x700 on=page.jpg
2026-12-03 15:48:31 UTC  READINGS  places=17 letters=17 seen_sha256=74f7b6be21e383d00bd2e4770f122e7e23a9a9e11b6f648e3dabe3be4f097b8c
2026-12-03 15:53:44 UTC  APPLY  places=17 changed=17 page_sha256=e8e912be453ae90f43a3a4e966d601c9587ccfd3ca5c23396ba6a02982c8c3b4 answers_sha256=5c722109c9d2122c09bb2e2de3764c8c83662f120d04ff48415e7eb89e05c541 unknown_commands=0
2026-12-03 15:53:44 UTC  DONE  all conditions hold
2026-12-03 16:08:55 UTC  APPLY  places=17 changed=17 page_sha256=46d9ed39a5f17765651a52637d90d1bb114000a1aa726cf71dad61dfbab5dfcc answers_sha256=f3c7326d52d9ff36b5de28b70909829e4fb510c35580c511a9bd1664742e185e unknown_commands=0
2026-12-03 16:08:55 UTC  DONE  all conditions hold
2026-12-03 16:14:24 UTC  DONE  all conditions hold
```
