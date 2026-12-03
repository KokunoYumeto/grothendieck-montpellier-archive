# How the run worked: Q157x2_24_157-2_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_24_157-2_118

Page: cote 157-2, scan 118. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:52 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=18
2026-12-03 15:42:02 UTC  CROP  P04 P04_c01.jpg scan_box=915,418,1099,525 size=700x407 on=G02
2026-12-03 15:42:02 UTC  CROP  P05 P05_c01.jpg scan_box=267,718,355,810 size=670x700 on=G02
2026-12-03 15:42:02 UTC  CROP  P06 P06_c01.jpg scan_box=1291,634,1560,723 size=700x232 on=G02
2026-12-03 15:42:03 UTC  CROP  P10 P10_c01.jpg scan_box=731,941,979,1055 size=700x322 on=G03
2026-12-03 15:42:03 UTC  CROP  P11 P11_c01.jpg scan_box=1084,1123,1296,1203 size=700x264 on=G03
2026-12-03 15:42:03 UTC  CROP  P13 P13_c01.jpg scan_box=1490,1466,1623,1540 size=700x389 on=G04
2026-12-03 15:42:04 UTC  CROP  P14 P14_c01.jpg scan_box=1343,1583,1428,1673 size=661x700 on=G03
2026-12-03 15:42:04 UTC  CROP  P15 P15_c01.jpg scan_box=940,1646,1118,1739 size=700x366 on=G03
2026-12-03 15:42:04 UTC  CROP  P18 P18_c01.jpg scan_box=433,1971,611,2085 size=700x448 on=G04
2026-12-03 15:42:05 UTC  CROP  P18 P18_c02.jpg scan_box=860,1913,1006,2018 size=700x503 on=G04
2026-12-03 15:42:05 UTC  CROP  P18 P18_c03.jpg scan_box=984,2158,1172,2259 size=700x376 on=G04
2026-12-03 15:42:49 UTC  CROP  P14 P14_c02.jpg scan_box=1334,1560,1438,1647 size=700x586 on=G04
2026-12-03 15:43:53 UTC  READINGS  places=9 letters=9 seen_sha256=fb05b60f2ac3a4b556fadc2181b66ff89677c45e33956e22e1aabc1f7e5ffb81
2026-12-03 15:45:40 UTC  CROP  X01 X01_c01.jpg scan_box=905,1236,1129,1322 size=700x269 on=G03
2026-12-03 15:48:11 UTC  APPLY  places=9 changed=8 page_sha256=48d271a8b070cf78bac93af322e868af466d8d72405e1f7696496c3a22e8cdb6 answers_sha256=7aa77af1e4c2df0b810ad49e6d2091982e1e0a091d2661b5fb5c92aa325c5687 unknown_commands=0
2026-12-03 15:48:11 UTC  DONE  all conditions hold
```
