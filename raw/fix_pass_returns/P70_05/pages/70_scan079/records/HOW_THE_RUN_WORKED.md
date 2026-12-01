# How the run worked: P70_05_70_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_05_70_079

Page: cote 70, scan 79. Written by tools/done.py from out/progress.log, 2026-12-01 18:41:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PLAIN | 3 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:37:21 UTC  PLACES  places=23 pictures=3 his=0 placed_by_map=18
2026-12-01 18:38:01 UTC  CROP  P01 P01_c01.jpg scan_box=303,383,522,465 size=700x262
2026-12-01 18:38:03 UTC  CROP  P01 P01_c02.jpg scan_box=1343,377,1453,461 size=700x535
2026-12-01 18:38:04 UTC  CROP  P02 P02_c01.jpg scan_box=733,459,997,530 size=700x188
2026-12-01 18:38:05 UTC  CROP  P03 P03_c01.jpg scan_box=1375,458,1602,539 size=700x250
2026-12-01 18:38:05 UTC  CROP  P05 P05_c01.jpg scan_box=651,519,840,601 size=700x304
2026-12-01 18:38:06 UTC  CROP  P06 P06_c01.jpg scan_box=1361,538,1620,601 size=700x170
2026-12-01 18:38:07 UTC  CROP  P06 P06_c02.jpg scan_box=298,612,560,680 size=700x182
2026-12-01 18:38:07 UTC  CROP  P07 P07_c01.jpg scan_box=897,579,1185,668 size=700x216
2026-12-01 18:38:08 UTC  CROP  P09 P09_c01.jpg scan_box=413,689,518,764 size=700x500
2026-12-01 18:38:09 UTC  CROP  P10 P10_c01.jpg scan_box=1319,689,1664,768 size=700x160
2026-12-01 18:38:11 UTC  CROP  P12 P12_c01.jpg scan_box=618,863,817,927 size=700x225
2026-12-01 18:38:12 UTC  CROP  P12 P12_c02.jpg scan_box=1226,866,1364,1040 size=555x700
2026-12-01 18:38:13 UTC  CROP  P13 P13_c01.jpg scan_box=134,926,659,987 size=700x81
2026-12-01 18:38:13 UTC  CROP  P14 P14_c01.jpg scan_box=150,976,473,1040 size=700x139
2026-12-01 18:38:14 UTC  CROP  P15 P15_c01.jpg scan_box=483,959,749,1022 size=700x166
2026-12-01 18:38:15 UTC  CROP  P16 P16_c01.jpg scan_box=650,976,845,1032 size=700x201
2026-12-01 18:38:16 UTC  CROP  P17 P17_c01.jpg scan_box=804,971,1070,1047 size=700x200
2026-12-01 18:38:16 UTC  CROP  P18 P18_c01.jpg scan_box=150,1039,909,1138 size=700x91
2026-12-01 18:38:17 UTC  CROP  P19 P19_c01.jpg scan_box=64,1182,553,1559 size=700x540 on=page.jpg
2026-12-01 18:38:18 UTC  CROP  P20 P20_c01.jpg scan_box=80,1362,248,1483 size=700x504 on=page.jpg
2026-12-01 18:38:19 UTC  CROP  P21 P21_c01.jpg scan_box=236,1386,360,1515 size=673x700 on=page.jpg
2026-12-01 18:38:20 UTC  CROP  P22 P22_c01.jpg scan_box=264,1155,400,1291 size=700x700 on=page.jpg
2026-12-01 18:38:20 UTC  CROP  P23 P23_c01.jpg scan_box=448,1198,569,1331 size=637x700 on=page.jpg
2026-12-01 18:38:20 UTC  CROP  P24 P24_c01.jpg scan_box=244,1278,360,1387 size=700x658 on=page.jpg
2026-12-01 18:38:21 UTC  CROP  P25 P25_c01.jpg scan_box=572,1302,781,1427 size=700x419 on=page.jpg
2026-12-01 18:39:08 UTC  READINGS  places=23 letters=45 seen_sha256=ab0e24e0206a3850fbac019cd9782be79d9e0e0e8c2703a6138058e770594625
2026-12-01 18:39:52 UTC  CROP  P12 P12_c03.jpg scan_box=1133,881,1229,970 size=700x649 on=G03
2026-12-01 18:41:18 UTC  APPLY  places=23 changed=13 page_sha256=bea5ad9e0884dd89c7599ea575f5e405e026457bd7e4b6668b087d0586af28bc answers_sha256=c435f4c1bf0a3ff6e3fe7c749f7d2644e1bee0cc6e9cfefeea9773e79f0f0bde unknown_commands=0
2026-12-01 18:41:19 UTC  DONE  all conditions hold
```
