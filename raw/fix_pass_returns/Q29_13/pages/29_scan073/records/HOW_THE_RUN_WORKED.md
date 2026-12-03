# How the run worked: Q29_13_29_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_13_29_073

Page: cote 29, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:54 UTC  PLACES  places=14 pictures=5 his=3 placed_by_map=18
2026-12-03 15:20:00 UTC  CROP  P01 P01_c01.jpg scan_box=1559,25,1659,78 size=700x371
2026-12-03 15:20:01 UTC  CROP  P02 P02_c01.jpg scan_box=1051,100,1244,177 size=700x279
2026-12-03 15:20:01 UTC  CROP  P03 P03_c01.jpg scan_box=296,176,642,255 size=700x160
2026-12-03 15:20:02 UTC  CROP  P04 P04_c01.jpg scan_box=1369,180,1607,266 size=700x253
2026-12-03 15:20:03 UTC  CROP  P05 P05_c01.jpg scan_box=752,499,904,603 size=700x479
2026-12-03 15:20:03 UTC  CROP  P05 P05_c02.jpg scan_box=1243,501,1390,611 size=700x524
2026-12-03 15:20:04 UTC  CROP  P06 P06_c01.jpg scan_box=666,939,799,1059 size=700x632
2026-12-03 15:20:04 UTC  CROP  P06 P06_c02.jpg scan_box=1209,938,1341,1049 size=700x589
2026-12-03 15:20:05 UTC  CROP  P08 P08_c01.jpg scan_box=1217,1226,1424,1306 size=700x271
2026-12-03 15:20:05 UTC  CROP  P09 P09_c01.jpg scan_box=677,1600,1040,1783 size=700x353
2026-12-03 15:20:06 UTC  CROP  P10 P10_c01.jpg scan_box=353,1819,472,1875 size=700x329
2026-12-03 15:20:07 UTC  CROP  P12 P12_c01.jpg scan_box=632,1816,865,1890 size=700x222
2026-12-03 15:20:07 UTC  CROP  P13 P13_c01.jpg scan_box=1247,1784,1366,1898 size=700x671
2026-12-03 15:20:08 UTC  CROP  P14 P14_c01.jpg scan_box=1474,1812,1597,1872 size=700x341
2026-12-03 15:20:09 UTC  CROP  P16 P16_c01.jpg scan_box=913,1917,1035,1981 size=700x367
2026-12-03 15:20:09 UTC  CROP  P20 P20_c01.jpg scan_box=49,863,306,1020 size=700x428
2026-12-03 15:21:26 UTC  READINGS  places=14 letters=26 seen_sha256=9bb69cb8989d55863c98463be64bb555fcfcec1a3939648f0f80dd300252589a
2026-12-03 15:22:49 UTC  CROP  P06 P06_c03.jpg scan_box=397,940,673,1085 size=700x368 on=page.jpg
2026-12-03 15:22:51 UTC  CROP  X01 X01_c01.jpg scan_box=57,1903,271,2002 size=700x324 on=G05
2026-12-03 15:22:52 UTC  CROP  X02 X02_c01.jpg scan_box=30,271,272,482 size=700x610 on=page.jpg
2026-12-03 15:25:01 UTC  APPLY  places=14 changed=9 page_sha256=f3977d87be3c507bcb5de3b74e639a1d86b410b5513e2cadbf95aceb39d121ea answers_sha256=b6ebf9209744b1dcf516339170ea822e0223d0428d38b8c8f766e7082bc0b8c4 unknown_commands=0
2026-12-03 15:25:01 UTC  DONE  all conditions hold
```
