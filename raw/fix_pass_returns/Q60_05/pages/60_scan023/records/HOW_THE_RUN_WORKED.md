# How the run worked: Q60_05_60_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_05_60_023

Page: cote 60, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:30 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=16
2026-12-02 12:51:25 UTC  CROP  P01 P01_c01.jpg scan_box=258,37,1025,205 size=700x153
2026-12-02 12:51:26 UTC  CROP  P02 P02_c01.jpg scan_box=383,122,777,202 size=700x142
2026-12-02 12:51:26 UTC  CROP  P03 P03_c01.jpg scan_box=654,236,777,295 size=700x336
2026-12-02 12:51:26 UTC  CROP  P04 P04_c01.jpg scan_box=268,310,505,407 size=700x286
2026-12-02 12:51:26 UTC  CROP  P05 P05_c01.jpg scan_box=943,309,1113,388 size=700x325
2026-12-02 12:51:26 UTC  CROP  P06 P06_c01.jpg scan_box=542,644,792,734 size=700x252
2026-12-02 12:51:27 UTC  CROP  P08 P08_c01.jpg scan_box=911,785,990,884 size=559x700
2026-12-02 12:51:27 UTC  CROP  P10 P10_c01.jpg scan_box=246,1040,417,1127 size=700x356
2026-12-02 12:51:27 UTC  CROP  P10 P10_c02.jpg scan_box=711,1007,876,1120 size=700x479
2026-12-02 12:51:27 UTC  CROP  P11 P11_c01.jpg scan_box=377,1156,439,1218 size=700x700
2026-12-02 12:51:28 UTC  CROP  P13 P13_c01.jpg scan_box=241,1246,572,1329 size=700x176
2026-12-02 12:51:28 UTC  CROP  P14 P14_c01.jpg scan_box=1038,1211,1128,1277 size=700x513
2026-12-02 12:51:28 UTC  CROP  P15 P15_c01.jpg scan_box=1240,1210,1309,1269 size=700x599
2026-12-02 12:51:28 UTC  CROP  P16 P16_c01.jpg scan_box=458,1419,736,1541 size=700x307
2026-12-02 12:51:28 UTC  CROP  P16 P16_c02.jpg scan_box=872,1393,1178,1528 size=700x309
2026-12-02 12:51:29 UTC  CROP  P17 P17_c01.jpg scan_box=963,516,1615,666 size=700x161 on=G01
2026-12-02 12:51:29 UTC  CROP  P19 P19_c01.jpg scan_box=770,1501,1543,1616 size=700x104 on=G03
2026-12-02 12:52:35 UTC  READINGS  places=15 letters=30 seen_sha256=f08ee1b20ca790d84bbc6bed8845cabd0996bd9cf8b25b74d5931b2aec88e7f1
2026-12-02 12:53:39 UTC  CROP  P01 P01_c02.jpg scan_box=265,125,474,202 size=700x258
2026-12-02 12:53:39 UTC  CROP  P04 P04_c02.jpg scan_box=1430,216,1556,273 size=700x317
2026-12-02 12:53:39 UTC  CROP  P06 P06_c02.jpg scan_box=594,655,788,736 size=700x292
2026-12-02 12:56:16 UTC  APPLY  places=15 changed=10 page_sha256=319a8f5a318ac02fb3c445d296075c35f0fba60d778a72d08cbe0626332cd595 answers_sha256=1e519e08d2e7e6c1932ad15dff9b87cae8a01e59d35ad7426d6c64028aba650d unknown_commands=0
2026-12-02 12:56:17 UTC  DONE  all conditions hold
2026-12-02 13:29:20 UTC  DONE  all conditions hold
```
