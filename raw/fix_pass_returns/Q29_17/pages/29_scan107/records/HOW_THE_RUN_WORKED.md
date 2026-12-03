# How the run worked: Q29_17_29_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_17_29_107

Page: cote 29, scan 107. Written by tools/done.py from out/progress.log, 2026-12-03 15:39:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:12:57 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=6
2026-12-03 15:14:39 UTC  CROP  P02 P02_c01.jpg scan_box=443,151,584,331 size=548x700 on=page.jpg
2026-12-03 15:14:39 UTC  CROP  P03 P03_c01.jpg scan_box=463,198,580,296 size=700x586 on=page.jpg
2026-12-03 15:14:40 UTC  CROP  P04 P04_c01.jpg scan_box=916,462,1109,539 size=700x279
2026-12-03 15:14:40 UTC  CROP  P04 P04_c02.jpg scan_box=1226,458,1471,541 size=700x237
2026-12-03 15:14:40 UTC  CROP  P04 P04_c03.jpg scan_box=1225,627,1513,707 size=700x194
2026-12-03 15:14:40 UTC  CROP  P05 P05_c01.jpg scan_box=114,651,385,829 size=700x460 on=G01
2026-12-03 15:14:41 UTC  CROP  P06 P06_c01.jpg scan_box=113,829,339,906 size=700x238 on=G02
2026-12-03 15:14:41 UTC  CROP  P07 P07_c01.jpg scan_box=208,903,299,979 size=700x585
2026-12-03 15:14:41 UTC  CROP  P07 P07_c02.jpg scan_box=439,844,560,981 size=618x700
2026-12-03 15:14:41 UTC  CROP  P08 P08_c01.jpg scan_box=438,963,533,1066 size=646x700
2026-12-03 15:14:42 UTC  CROP  P08 P08_c02.jpg scan_box=1369,994,1447,1054 size=700x538
2026-12-03 15:14:42 UTC  CROP  P09 P09_c01.jpg scan_box=959,1121,1426,1233 size=700x168
2026-12-03 15:14:42 UTC  CROP  P10 P10_c01.jpg scan_box=1080,1321,1267,1408 size=700x326
2026-12-03 15:14:43 UTC  CROP  P11 P11_c01.jpg scan_box=855,1445,1172,1503 size=700x128 on=G03
2026-12-03 15:14:43 UTC  CROP  P13 P13_c01.jpg scan_box=175,1554,308,1948 size=236x700 on=page.jpg
2026-12-03 15:16:18 UTC  READINGS  places=11 letters=19 seen_sha256=1c50f0190394615f54c46ab4abadfa9b3d9a40dc7ddcf0cac7ae5af6a1de0614
2026-12-03 15:18:29 UTC  CROP  X01 X01_c01.jpg scan_box=311,645,367,729 size=467x700 on=G01
2026-12-03 15:18:29 UTC  CROP  X02 X02_c01.jpg scan_box=856,1447,938,1494 size=700x401 on=G03
2026-12-03 15:20:06 UTC  APPLY  places=11 changed=8 page_sha256=e82fa607c2c50b6c03400160ba1707f0894e7df5426ea04f67e63e482508941a answers_sha256=971b2a988336801911f1ac3cf15ce6cbd496dbe589fbe66a1c4e17648d86a065 unknown_commands=0
2026-12-03 15:20:06 UTC  DONE  all conditions hold
2026-12-03 15:39:07 UTC  DONE  all conditions hold
```
