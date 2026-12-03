# How the run worked: Q123_01_123_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_01_123_010

Page: cote 123, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 12:20:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:12:42 UTC  PLACES  places=12 pictures=4 his=2 placed_by_map=19
2026-12-03 12:13:42 UTC  CROP  P02 P02_c01.jpg scan_box=659,71,752,141 size=700x527
2026-12-03 12:13:42 UTC  CROP  P03 P03_c01.jpg scan_box=188,141,604,266 size=700x210
2026-12-03 12:13:43 UTC  CROP  P03 P03_c02.jpg scan_box=742,134,868,353 size=403x700
2026-12-03 12:13:43 UTC  CROP  P03 P03_c03.jpg scan_box=382,285,616,427 size=700x425
2026-12-03 12:13:43 UTC  CROP  P05 P05_c01.jpg scan_box=1393,415,1457,487 size=622x700
2026-12-03 12:13:43 UTC  CROP  P08 P08_c01.jpg scan_box=475,844,720,945 size=700x289
2026-12-03 12:13:43 UTC  CROP  P08 P08_c02.jpg scan_box=810,818,1118,924 size=700x241
2026-12-03 12:13:43 UTC  CROP  P09 P09_c01.jpg scan_box=500,1023,788,1115 size=700x224
2026-12-03 12:13:43 UTC  CROP  P09 P09_c02.jpg scan_box=545,1089,1178,1222 size=700x147
2026-12-03 12:13:44 UTC  CROP  P09 P09_c03.jpg scan_box=1239,929,1648,1039 size=700x188
2026-12-03 12:13:44 UTC  CROP  P09 P09_c04.jpg scan_box=1097,1129,1640,1245 size=700x150
2026-12-03 12:13:44 UTC  CROP  P11 P11_c01.jpg scan_box=331,1383,596,1503 size=700x317
2026-12-03 12:13:44 UTC  CROP  P12 P12_c01.jpg scan_box=721,1406,791,1473 size=700x670
2026-12-03 12:13:44 UTC  CROP  P13 P13_c01.jpg scan_box=1408,1345,1632,1419 size=700x231
2026-12-03 12:13:44 UTC  CROP  P15 P15_c01.jpg scan_box=407,1616,742,1782 size=700x347
2026-12-03 12:13:44 UTC  CROP  P17 P17_c01.jpg scan_box=287,1913,411,1979 size=700x373
2026-12-03 12:13:45 UTC  CROP  P19 P19_c01.jpg scan_box=279,1989,406,2083 size=700x518
2026-12-03 12:15:46 UTC  READINGS  places=12 letters=24 seen_sha256=0177f77e7a014e43c98dc0b40d50721b613c81a73e987a84a1fe58cf497e758c
2026-12-03 12:19:38 UTC  APPLY  places=12 changed=6 page_sha256=ed82e3702c305b6a7b4c4ec04108994738926fa49573970d14844287f97f6f14 answers_sha256=e2ad852629df423e7d33c3a4fe520fb397ffa5cbcaf08f320c52405230608c00 unknown_commands=0
2026-12-03 12:19:38 UTC  DONE  all conditions hold
2026-12-03 12:20:24 UTC  DONE  all conditions hold
```
