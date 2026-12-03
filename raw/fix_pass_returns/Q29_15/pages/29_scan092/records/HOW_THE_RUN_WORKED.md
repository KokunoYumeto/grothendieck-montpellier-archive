# How the run worked: Q29_15_29_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_15_29_092

Page: cote 29, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:00:21 UTC  PLACES  places=19 pictures=4 his=6 placed_by_map=23
2026-12-03 15:01:23 UTC  CROP  P02 P02_c01.jpg scan_box=664,126,749,196 size=700x576
2026-12-03 15:01:23 UTC  CROP  P03 P03_c01.jpg scan_box=1008,118,1463,213 size=700x146
2026-12-03 15:01:23 UTC  CROP  P04 P04_c01.jpg scan_box=255,244,588,328 size=700x177
2026-12-03 15:01:24 UTC  CROP  P05 P05_c01.jpg scan_box=589,317,1138,424 size=700x136
2026-12-03 15:01:24 UTC  CROP  P06 P06_c01.jpg scan_box=282,433,510,524 size=700x279
2026-12-03 15:01:24 UTC  CROP  P07 P07_c01.jpg scan_box=1299,541,1657,649 size=700x211
2026-12-03 15:01:24 UTC  CROP  P08 P08_c01.jpg scan_box=682,758,1113,861 size=700x167
2026-12-03 15:01:25 UTC  CROP  P10 P10_c01.jpg scan_box=1422,904,1621,983 size=700x278
2026-12-03 15:01:25 UTC  CROP  P11 P11_c01.jpg scan_box=310,1039,410,1127 size=700x616
2026-12-03 15:01:25 UTC  CROP  P12 P12_c01.jpg scan_box=743,1133,909,1204 size=700x299
2026-12-03 15:01:25 UTC  CROP  P14 P14_c01.jpg scan_box=337,1346,668,1460 size=700x241
2026-12-03 15:01:26 UTC  CROP  P15 P15_c01.jpg scan_box=857,1335,1140,1444 size=700x270
2026-12-03 15:01:26 UTC  CROP  P16 P16_c01.jpg scan_box=331,1475,500,1567 size=700x381
2026-12-03 15:01:26 UTC  CROP  P17 P17_c01.jpg scan_box=1147,1461,1249,1549 size=700x604
2026-12-03 15:01:26 UTC  CROP  P18 P18_c01.jpg scan_box=752,1559,927,1662 size=700x412
2026-12-03 15:01:26 UTC  CROP  P21 P21_c01.jpg scan_box=343,1808,515,1906 size=700x399
2026-12-03 15:01:27 UTC  CROP  P22 P22_c01.jpg scan_box=774,1741,1197,1838 size=700x161
2026-12-03 15:01:27 UTC  CROP  P23 P23_c01.jpg scan_box=734,2012,1194,2119 size=700x163
2026-12-03 15:01:27 UTC  CROP  P24 P24_c01.jpg scan_box=24,1984,351,2146 size=700x347 on=G04
2026-12-03 15:02:41 UTC  READINGS  places=19 letters=37 seen_sha256=5c3a227c55c3489da97d3c53df0f9fe329bc159ea4f2e73fca5c786e6ba62f6a
2026-12-03 15:03:25 UTC  CROP  P23 P23_c02.jpg scan_box=998,2004,1290,2082 size=700x187
2026-12-03 15:03:25 UTC  CROP  P24 P24_c02.jpg scan_box=29,1995,295,2088 size=700x245 on=G04
2026-12-03 15:04:58 UTC  CROP  X01 X01_c01.jpg scan_box=578,1959,991,2041 size=700x139 on=G04
2026-12-03 15:04:58 UTC  CROP  X02 X02_c01.jpg scan_box=347,1679,938,1779 size=700x118 on=G04
2026-12-03 15:06:44 UTC  APPLY  places=19 changed=15 page_sha256=d179647ca535e3abc64b7baaa4c8ae6a33f4d6424a4e164956b8c19077f6f2c2 answers_sha256=35af730d689056c637ea56b0a3a40309284ceab2cb054ad6f50a21cb71772f1c unknown_commands=0
2026-12-03 15:06:44 UTC  DONE  all conditions hold
2026-12-03 15:12:37 UTC  APPLY  places=19 changed=15 page_sha256=3d27fe99e76a7e204eccff6d3e35673a5f6a276f61b42682e09391d238b5f932 answers_sha256=0b3a2e5842386e154b42932c6a973dd2e5871f29724db52d07308fa6725943d0 unknown_commands=0
2026-12-03 15:12:37 UTC  DONE  all conditions hold
2026-12-03 15:22:15 UTC  DONE  all conditions hold
2026-12-03 15:24:55 UTC  DONE  all conditions hold
```
