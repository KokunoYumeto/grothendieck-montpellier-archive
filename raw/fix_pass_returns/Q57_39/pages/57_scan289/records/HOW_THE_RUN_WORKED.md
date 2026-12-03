# How the run worked: Q57_39_57_289

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_39_57_289

Page: cote 57, scan 289. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:03:46 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=32
2026-12-03 15:04:34 UTC  CROP  P04 P04_c01.jpg scan_box=102,540,414,666 size=700x283
2026-12-03 15:04:34 UTC  CROP  P04 P04_c02.jpg scan_box=97,670,491,748 size=700x139
2026-12-03 15:04:34 UTC  CROP  P05 P05_c01.jpg scan_box=587,805,756,937 size=700x547
2026-12-03 15:04:34 UTC  CROP  P06 P06_c01.jpg scan_box=532,952,838,1028 size=700x174
2026-12-03 15:04:35 UTC  CROP  P07 P07_c01.jpg scan_box=906,948,1186,1003 size=700x138
2026-12-03 15:04:35 UTC  CROP  P08 P08_c01.jpg scan_box=404,1043,702,1122 size=700x186
2026-12-03 15:04:35 UTC  CROP  P09 P09_c01.jpg scan_box=736,992,1092,1076 size=700x165
2026-12-03 15:04:35 UTC  CROP  P10 P10_c01.jpg scan_box=1265,1013,1429,1095 size=700x350
2026-12-03 15:04:35 UTC  CROP  P11 P11_c01.jpg scan_box=1409,1007,1614,1070 size=700x215
2026-12-03 15:04:36 UTC  CROP  P12 P12_c01.jpg scan_box=573,1112,832,1305 size=700x522
2026-12-03 15:04:36 UTC  CROP  P15 P15_c01.jpg scan_box=1016,1294,1118,1385 size=700x625
2026-12-03 15:05:12 UTC  CROP  P04 P04_c03.jpg scan_box=196,679,413,753 size=700x239
2026-12-03 15:05:12 UTC  CROP  P17 P17_c01.jpg scan_box=577,1474,718,1564 size=700x447
2026-12-03 15:05:12 UTC  CROP  P18 P18_c01.jpg scan_box=853,1465,904,1541 size=470x700
2026-12-03 15:05:12 UTC  CROP  P19 P19_c01.jpg scan_box=1206,1445,1309,1532 size=700x591
2026-12-03 15:05:13 UTC  CROP  P22 P22_c01.jpg scan_box=1082,1519,1567,1609 size=700x130
2026-12-03 15:05:13 UTC  CROP  P23 P23_c01.jpg scan_box=378,1690,684,1789 size=700x226
2026-12-03 15:05:13 UTC  CROP  P25 P25_c01.jpg scan_box=255,1854,642,1932 size=700x141
2026-12-03 15:05:13 UTC  CROP  P26 P26_c01.jpg scan_box=702,1923,975,1984 size=700x156
2026-12-03 15:05:13 UTC  CROP  P32 P32_c01.jpg scan_box=483,2037,997,2129 size=700x125
2026-12-03 15:06:32 UTC  READINGS  places=18 letters=36 seen_sha256=352e8d4ea4add2e14dd95ef735e777020f4b9e811551de235ca961b5e47099e9
2026-12-03 15:08:01 UTC  CROP  X01 X01_c01.jpg scan_box=488,2035,965,2136 size=700x148 on=G05
2026-12-03 15:09:11 UTC  APPLY  places=18 changed=7 page_sha256=91c159bdf7a1d78deb4d9d0b2187181f2fcc76d54ffedf393e9b363101d8ae3a answers_sha256=789dda9dfca9be906fd9eb0da61b188207a5f64ef4846ebd5fb3c39d580dff66 unknown_commands=0
2026-12-03 15:09:12 UTC  DONE  all conditions hold
```
