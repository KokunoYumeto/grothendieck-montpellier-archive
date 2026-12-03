# How the run worked: Q156x1_04_156-1_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_04_156-1_019

Page: cote 156-1, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:06:39 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-03 15:07:46 UTC  CROP  P01 P01_c01.jpg scan_box=1052,181,1221,261 size=700x331
2026-12-03 15:07:46 UTC  CROP  P02 P02_c01.jpg scan_box=1334,186,1524,259 size=700x269
2026-12-03 15:07:46 UTC  CROP  P03 P03_c01.jpg scan_box=1092,288,1245,341 size=700x242
2026-12-03 15:07:46 UTC  CROP  P05 P05_c01.jpg scan_box=651,412,828,479 size=700x265
2026-12-03 15:07:46 UTC  CROP  P06 P06_c01.jpg scan_box=1189,378,1345,479 size=700x453
2026-12-03 15:07:46 UTC  CROP  P07 P07_c01.jpg scan_box=1411,501,1592,590 size=700x344
2026-12-03 15:07:47 UTC  CROP  P08 P08_c01.jpg scan_box=635,566,1005,709 size=700x271
2026-12-03 15:07:47 UTC  CROP  P09 P09_c01.jpg scan_box=1203,661,1603,748 size=700x152
2026-12-03 15:07:47 UTC  CROP  P14 P14_c01.jpg scan_box=284,1892,424,1981 size=700x445
2026-12-03 15:07:47 UTC  CROP  P15 P15_c01.jpg scan_box=963,1829,1231,1948 size=700x311
2026-12-03 15:07:47 UTC  CROP  P16 P16_c01.jpg scan_box=683,1964,1021,2074 size=700x228
2026-12-03 15:07:48 UTC  CROP  P17 P17_c01.jpg scan_box=308,2200,443,2316 size=700x601
2026-12-03 15:07:48 UTC  CROP  P18 P18_c01.jpg scan_box=12,1501,376,1803 size=700x581 on=G04
2026-12-03 15:07:48 UTC  CROP  X01 X01_c01.jpg scan_box=38,2013,365,2236 size=700x477 on=G04
2026-12-03 15:07:48 UTC  CROP  X02 X02_c01.jpg scan_box=941,1543,1204,1623 size=700x213 on=G03
2026-12-03 15:08:54 UTC  CROP  X01 X01_c02.jpg scan_box=27,1874,359,2095 size=700x466 on=G04
2026-12-03 15:09:41 UTC  READINGS  places=14 letters=27 seen_sha256=6e0eb4a7092bea8a587c41a8a23ed6c318fe5a9e1ab10dc694f4dd225279242f
2026-12-03 15:12:45 UTC  APPLY  places=14 changed=13 page_sha256=bb0b19db78ce8d7ce9bf68e0ab975c4ec97489089fc260920f4fe5fb31e49a46 answers_sha256=4336e07b0349def2f90b444c503116550990ec8f4ddcafe662a9866b7bb541ed unknown_commands=0
2026-12-03 15:12:45 UTC  DONE  all conditions hold
2026-12-03 15:26:23 UTC  DONE  all conditions hold
```
