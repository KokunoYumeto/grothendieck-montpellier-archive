# How the run worked: Q29_19_29_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_19_29_133

Page: cote 29, scan 133. Written by tools/done.py from out/progress.log, 2026-12-03 15:10:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:04:12 UTC  PLACES  places=20 pictures=5 his=6 placed_by_map=24
2026-12-03 15:05:12 UTC  CROP  P01 P01_c01.jpg scan_box=223,122,340,200 size=700x467
2026-12-03 15:05:13 UTC  CROP  P02 P02_c01.jpg scan_box=288,263,564,354 size=700x231
2026-12-03 15:05:13 UTC  CROP  P03 P03_c01.jpg scan_box=675,343,1124,461 size=700x184
2026-12-03 15:05:14 UTC  CROP  P04 P04_c01.jpg scan_box=1100,590,1351,691 size=700x282
2026-12-03 15:05:14 UTC  CROP  P06 P06_c01.jpg scan_box=1054,768,1347,852 size=700x201
2026-12-03 15:05:15 UTC  CROP  P07 P07_c01.jpg scan_box=498,988,585,1057 size=700x555
2026-12-03 15:05:16 UTC  CROP  P09 P09_c01.jpg scan_box=577,1043,644,1102 size=700x616
2026-12-03 15:05:16 UTC  CROP  P10 P10_c01.jpg scan_box=1040,1041,1146,1100 size=700x390
2026-12-03 15:05:17 UTC  CROP  P11 P11_c01.jpg scan_box=1294,1041,1454,1110 size=700x302
2026-12-03 15:05:17 UTC  CROP  P12 P12_c01.jpg scan_box=492,1093,793,1161 size=700x158
2026-12-03 15:05:18 UTC  CROP  P13 P13_c01.jpg scan_box=1121,1151,1384,1243 size=700x245
2026-12-03 15:05:18 UTC  CROP  P14 P14_c01.jpg scan_box=520,1256,703,1331 size=700x287
2026-12-03 15:05:19 UTC  CROP  P15 P15_c01.jpg scan_box=178,1372,590,1455 size=700x141
2026-12-03 15:05:19 UTC  CROP  P16 P16_c01.jpg scan_box=289,1523,803,1626 size=700x140
2026-12-03 15:05:20 UTC  CROP  P17 P17_c01.jpg scan_box=832,1545,921,1622 size=700x606
2026-12-03 15:05:20 UTC  CROP  P18 P18_c01.jpg scan_box=502,1616,676,1705 size=700x358
2026-12-03 15:05:21 UTC  CROP  P20 P20_c01.jpg scan_box=647,1694,1296,1769 size=700x81
2026-12-03 15:05:21 UTC  CROP  P21 P21_c01.jpg scan_box=232,1807,327,1897 size=700x663
2026-12-03 15:05:22 UTC  CROP  P22 P22_c01.jpg scan_box=292,1771,515,1886 size=700x361
2026-12-03 15:05:22 UTC  CROP  P24 P24_c01.jpg scan_box=505,1976,722,2074 size=700x316
2026-12-03 15:05:23 UTC  CROP  P24 P24_c02.jpg scan_box=735,1972,918,2063 size=700x348
2026-12-03 15:07:05 UTC  CROP  P09 P09_c02.jpg scan_box=499,1026,646,1104 size=700x371
2026-12-03 15:07:42 UTC  READINGS  places=20 letters=39 seen_sha256=e942157360cf76e65bc06aa466ccae1ad7f77b7138ee70906e5d37db88837ea2
2026-12-03 15:10:23 UTC  APPLY  places=20 changed=10 page_sha256=6207fa45739b8e34f1263580842e5f2bef3222bd28ec3e3f8510bc493c00a594 answers_sha256=6fe3efadf82c19105cdeabf130b17d70ffeddb94ba884710c701e52049ff9cd5 unknown_commands=0
2026-12-03 15:10:23 UTC  DONE  all conditions hold
```
