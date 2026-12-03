# How the run worked: Q157x1_47_157-1_240

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_47_157-1_240

Page: cote 157-1, scan 240. Written by tools/done.py from out/progress.log, 2026-12-03 16:26:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:42 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=16
2026-12-03 16:09:43 UTC  CROP  P02 P02_c01.jpg scan_box=1298,362,1659,454 size=700x178
2026-12-03 16:09:43 UTC  CROP  P05 P05_c01.jpg scan_box=1341,891,1632,996 size=700x253
2026-12-03 16:09:44 UTC  CROP  P06 P06_c01.jpg scan_box=550,1320,740,1467 size=700x542
2026-12-03 16:09:44 UTC  CROP  P07 P07_c01.jpg scan_box=1131,1413,1366,1503 size=700x268
2026-12-03 16:09:45 UTC  CROP  P08 P08_c01.jpg scan_box=484,1662,636,1769 size=700x493
2026-12-03 16:09:45 UTC  CROP  P09 P09_c01.jpg scan_box=1278,1695,1456,1809 size=700x448
2026-12-03 16:09:46 UTC  CROP  P10 P10_c01.jpg scan_box=585,1820,755,1945 size=700x515
2026-12-03 16:09:46 UTC  CROP  P12 P12_c01.jpg scan_box=959,1987,1200,2083 size=700x279
2026-12-03 16:09:47 UTC  CROP  P15 P15_c01.jpg scan_box=703,2219,1190,2348 size=700x185
2026-12-03 16:09:47 UTC  CROP  P11 P11_c01.jpg scan_box=877,1881,1168,2017 size=700x327 on=G04
2026-12-03 16:11:23 UTC  READINGS  places=9 letters=9 seen_sha256=5a980cf0a11a86e948f8e0083e29fdd78087cd39322360706b7301c318fc7f26
2026-12-03 16:12:42 UTC  CROP  X01 X01_c01.jpg scan_box=444,1555,602,1679 size=700x549 on=G03
2026-12-03 16:14:41 UTC  CROP  X02 X02_c01.jpg scan_box=284,602,482,691 size=700x315 on=G01
2026-12-03 16:14:42 UTC  CROP  X03 X03_c01.jpg scan_box=432,1150,568,1231 size=700x417 on=G03
2026-12-03 16:16:21 UTC  APPLY  places=9 changed=8 page_sha256=6557eea41102319c56da72b63d3254c0d65e6b1fb6fd236d7b9b14b700aa82f1 answers_sha256=d5bba5565b18fe4c3f3d1dec383c67e4ac7ef0fa20e031a5552ae106bd84f8d4 unknown_commands=0
2026-12-03 16:16:22 UTC  DONE  all conditions hold
2026-12-03 16:26:35 UTC  DONE  all conditions hold
```
