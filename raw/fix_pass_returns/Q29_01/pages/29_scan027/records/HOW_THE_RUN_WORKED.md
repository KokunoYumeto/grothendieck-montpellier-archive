# How the run worked: Q29_01_29_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_01_29_027

Page: cote 29, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:41 UTC  PLACES  places=15 pictures=6 his=5 placed_by_map=20
2026-12-03 15:17:58 UTC  CROP  P01 P01_c01.jpg scan_box=475,246,572,304 size=700x419
2026-12-03 15:17:58 UTC  CROP  P04 P04_c01.jpg scan_box=1047,371,1198,438 size=700x311
2026-12-03 15:17:58 UTC  CROP  P05 P05_c01.jpg scan_box=1138,389,1350,458 size=700x228
2026-12-03 15:17:58 UTC  CROP  P06 P06_c01.jpg scan_box=1196,460,1421,514 size=700x168
2026-12-03 15:17:59 UTC  CROP  P07 P07_c01.jpg scan_box=425,526,755,594 size=700x144
2026-12-03 15:17:59 UTC  CROP  P08 P08_c01.jpg scan_box=702,678,781,739 size=700x541
2026-12-03 15:17:59 UTC  CROP  P09 P09_c01.jpg scan_box=648,1041,809,1109 size=700x296
2026-12-03 15:18:00 UTC  CROP  P10 P10_c01.jpg scan_box=976,1179,1168,1253 size=700x270
2026-12-03 15:18:00 UTC  CROP  P11 P11_c01.jpg scan_box=649,1257,866,1314 size=700x184
2026-12-03 15:18:00 UTC  CROP  P12 P12_c01.jpg scan_box=919,1253,1148,1320 size=700x205
2026-12-03 15:18:00 UTC  CROP  P13 P13_c01.jpg scan_box=1372,1253,1517,1311 size=700x280
2026-12-03 15:18:00 UTC  CROP  P14 P14_c01.jpg scan_box=336,1394,404,1448 size=700x556
2026-12-03 15:18:01 UTC  CROP  P15 P15_c01.jpg scan_box=427,1361,685,1409 size=700x130
2026-12-03 15:18:01 UTC  CROP  P17 P17_c01.jpg scan_box=1494,1382,1667,1450 size=700x275
2026-12-03 15:18:01 UTC  CROP  P18 P18_c01.jpg scan_box=560,1508,790,1593 size=700x259
2026-12-03 15:18:01 UTC  CROP  P18 P18_c02.jpg scan_box=758,1734,952,1794 size=700x216
2026-12-03 15:18:02 UTC  CROP  P20 P20_c01.jpg scan_box=971,2000,1102,2060 size=700x321
2026-12-03 15:18:02 UTC  CROP  P21 P21_c01.jpg scan_box=1494,1989,1678,2061 size=700x274
2026-12-03 15:19:36 UTC  READINGS  places=15 letters=30 seen_sha256=50e9c9ee0f2d9f79f0a54bcba32c34266e5a2ef1bac54569c44f66b36fa7828d
2026-12-03 15:21:06 UTC  CROP  P05 P05_c02.jpg scan_box=1389,386,1464,458 size=700x672
2026-12-03 15:21:06 UTC  CROP  P02 P02_c01.jpg scan_box=443,311,783,375 size=700x132
2026-12-03 15:22:19 UTC  CROP  P18 P18_c03.jpg scan_box=949,1499,1178,1591 size=700x281
2026-12-03 15:24:00 UTC  APPLY  places=15 changed=4 page_sha256=550e3e979ade9236cc75ffb3c9dffc58dfedd8a0e13f0b18715caa3c267e6f97 answers_sha256=460bf8fe263a812d9594cd5fab6111827b4c6f6154b234fad5acd7bc31c7d786 unknown_commands=0
2026-12-03 15:24:00 UTC  DONE  all conditions hold
```
