# How the run worked: Q57_16_57_210

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_16_57_210

Page: cote 57, scan 210. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 11 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 25 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:45:08 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=42
2026-12-03 14:46:18 UTC  CROP  P02 P02_c01.jpg scan_box=678,159,745,244 size=552x700
2026-12-03 14:46:18 UTC  CROP  P09 P09_c01.jpg scan_box=1009,401,1292,470 size=700x171
2026-12-03 14:46:18 UTC  CROP  P11 P11_c01.jpg scan_box=882,493,995,575 size=700x508
2026-12-03 14:46:18 UTC  CROP  P12 P12_c01.jpg scan_box=1014,516,1344,588 size=700x153
2026-12-03 14:46:18 UTC  CROP  P14 P14_c01.jpg scan_box=1463,589,1544,676 size=652x700
2026-12-03 14:46:19 UTC  CROP  P15 P15_c01.jpg scan_box=1468,581,1640,664 size=700x338
2026-12-03 14:46:19 UTC  CROP  P16 P16_c01.jpg scan_box=407,635,1100,720 size=700x86
2026-12-03 14:46:19 UTC  CROP  P16 P16_c02.jpg scan_box=907,636,1663,720 size=700x78
2026-12-03 14:46:19 UTC  CROP  P17 P17_c01.jpg scan_box=436,704,531,781 size=700x567
2026-12-03 14:46:19 UTC  CROP  P18 P18_c01.jpg scan_box=554,707,637,758 size=700x430
2026-12-03 14:46:19 UTC  CROP  P19 P19_c01.jpg scan_box=1009,680,1448,793 size=700x180
2026-12-03 14:46:20 UTC  CROP  P20 P20_c01.jpg scan_box=923,807,1026,859 size=700x353
2026-12-03 14:47:06 UTC  CROP  P16 P16_c03.jpg scan_box=1164,628,1307,683 size=700x269
2026-12-03 14:47:07 UTC  CROP  P22 P22_c01.jpg scan_box=1357,946,1485,1047 size=700x552
2026-12-03 14:47:07 UTC  CROP  P23 P23_c01.jpg scan_box=248,1073,446,1138 size=700x230
2026-12-03 14:47:07 UTC  CROP  P24 P24_c01.jpg scan_box=1216,1160,1296,1247 size=644x700
2026-12-03 14:47:07 UTC  CROP  P25 P25_c01.jpg scan_box=417,1262,711,1329 size=700x160
2026-12-03 14:47:07 UTC  CROP  P26 P26_c01.jpg scan_box=1317,1282,1465,1350 size=700x322
2026-12-03 14:47:08 UTC  CROP  P27 P27_c01.jpg scan_box=1033,1372,1116,1446 size=700x624
2026-12-03 14:47:08 UTC  CROP  P28 P28_c01.jpg scan_box=303,1472,571,1532 size=700x157
2026-12-03 14:47:08 UTC  CROP  P29 P29_c01.jpg scan_box=592,1462,697,1567 size=700x700
2026-12-03 14:47:08 UTC  CROP  P31 P31_c01.jpg scan_box=1452,1494,1552,1583 size=700x623
2026-12-03 14:47:08 UTC  CROP  P32 P32_c01.jpg scan_box=805,1574,904,1655 size=700x573
2026-12-03 14:47:08 UTC  CROP  P34 P34_c01.jpg scan_box=451,1786,529,1863 size=700x691
2026-12-03 14:47:09 UTC  CROP  P35 P35_c01.jpg scan_box=859,1742,1367,1834 size=700x127
2026-12-03 14:47:09 UTC  CROP  P36 P36_c01.jpg scan_box=840,1883,963,1934 size=700x290
2026-12-03 14:47:09 UTC  CROP  P38 P38_c01.jpg scan_box=1231,1894,1310,1948 size=700x478
2026-12-03 14:47:09 UTC  CROP  P39 P39_c01.jpg scan_box=347,1957,854,2058 size=700x139
2026-12-03 14:47:09 UTC  CROP  P42 P42_c01.jpg scan_box=1428,2048,1524,2119 size=700x518
2026-12-03 14:48:25 UTC  READINGS  places=27 letters=53 seen_sha256=68d79201f8bb044091487517ae8224b947e1266927c43b4ec46b22c6689e64fb
2026-12-03 14:49:50 UTC  CROP  P05 P05_c01.jpg scan_box=650,257,839,364 size=700x396
2026-12-03 14:49:50 UTC  CROP  P04 P04_c01.jpg scan_box=783,164,1027,244 size=700x230
2026-12-03 14:50:59 UTC  APPLY  places=27 changed=18 page_sha256=8286b7b17f7a8ff0ab0deb5029fb168bf1206212f3dafb6e270632539d3e1d38 answers_sha256=053080db354a8ce4120ef589555470517cff03acc2862e26db12757e535e83ed unknown_commands=0
2026-12-03 14:50:59 UTC  DONE  all conditions hold
2026-12-03 15:09:09 UTC  DONE  all conditions hold
```
