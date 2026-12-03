# How the run worked: Q157x2_88_157-2_442

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_88_157-2_442

Page: cote 157-2, scan 442. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:09 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=24
2026-12-03 15:44:05 UTC  CROP  P02 P02_c01.jpg scan_box=1307,198,1567,280 size=700x221
2026-12-03 15:44:05 UTC  CROP  P04 P04_c01.jpg scan_box=1100,303,1194,393 size=700x670
2026-12-03 15:44:06 UTC  CROP  P05 P05_c01.jpg scan_box=1238,285,1345,384 size=700x648
2026-12-03 15:44:06 UTC  CROP  P06 P06_c01.jpg scan_box=1343,298,1439,366 size=700x496
2026-12-03 15:44:06 UTC  CROP  P08 P08_c01.jpg scan_box=1109,392,1232,491 size=700x563
2026-12-03 15:44:06 UTC  CROP  P10 P10_c01.jpg scan_box=1240,540,1398,658 size=700x523
2026-12-03 15:44:07 UTC  CROP  P13 P13_c01.jpg scan_box=350,927,435,1025 size=607x700
2026-12-03 15:44:07 UTC  CROP  P14 P14_c01.jpg scan_box=917,877,1048,975 size=700x524
2026-12-03 15:44:07 UTC  CROP  P15 P15_c01.jpg scan_box=1471,865,1602,938 size=700x390
2026-12-03 15:44:08 UTC  CROP  P17 P17_c01.jpg scan_box=1328,951,1422,1032 size=700x603
2026-12-03 15:44:08 UTC  CROP  P19 P19_c01.jpg scan_box=875,1152,1061,1238 size=700x324
2026-12-03 15:44:08 UTC  CROP  P24 P24_c01.jpg scan_box=879,1382,1005,1480 size=700x544
2026-12-03 15:44:08 UTC  CROP  P25 P25_c01.jpg scan_box=7,904,426,1435 size=552x700
2026-12-03 15:45:42 UTC  CROP  P25 P25_c02.jpg scan_box=212,917,413,1115 size=700x690 on=G02
2026-12-03 15:46:03 UTC  READINGS  places=13 letters=13 seen_sha256=5f93074dd2cd3b6fef03525c776e700807300363fa048f0222252c22ea7c1e26
2026-12-03 15:47:47 UTC  CROP  P18 P18_c01.jpg scan_box=1101,1023,1233,1125 size=700x541 on=G02
2026-12-03 15:50:07 UTC  CROP  X01 X01_c01.jpg scan_box=902,631,1280,721 size=700x167 on=G01
2026-12-03 15:52:29 UTC  APPLY  places=13 changed=9 page_sha256=e8a21fdd518032ddd5297962282d44a0d4818616f86b92482e4b068d7eca174a answers_sha256=173b03ef11606f8ae161981d56274499337b389fb1a34a44f02cb4372c4a7c1c unknown_commands=0
2026-12-03 15:52:30 UTC  DONE  all conditions hold
2026-12-03 15:53:02 UTC  DONE  all conditions hold
```
