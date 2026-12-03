# How the run worked: Q57_28_57_160

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_28_57_160

Page: cote 57, scan 160. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 7 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: P23 (none (G04 x0.65)).

## The log

```
2026-12-03 15:09:49 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=32
2026-12-03 15:11:06 UTC  CROP  P01 P01_c01.jpg scan_box=1250,34,1339,100 size=700x519
2026-12-03 15:11:06 UTC  CROP  P04 P04_c01.jpg scan_box=700,216,914,306 size=700x294
2026-12-03 15:11:07 UTC  CROP  P05 P05_c01.jpg scan_box=1004,215,1468,314 size=700x149
2026-12-03 15:11:07 UTC  CROP  P06 P06_c01.jpg scan_box=1380,145,1754,290 size=700x271 on=G01
2026-12-03 15:11:07 UTC  CROP  P07 P07_c01.jpg scan_box=681,336,1042,459 size=700x239
2026-12-03 15:11:07 UTC  CROP  P08 P08_c01.jpg scan_box=707,522,1176,670 size=700x221
2026-12-03 15:11:08 UTC  CROP  P09 P09_c01.jpg scan_box=386,653,628,752 size=700x286
2026-12-03 15:11:08 UTC  CROP  P10 P10_c01.jpg scan_box=725,653,893,761 size=700x450
2026-12-03 15:11:08 UTC  CROP  P11 P11_c01.jpg scan_box=705,709,1316,847 size=700x158
2026-12-03 15:11:08 UTC  CROP  P12 P12_c01.jpg scan_box=1338,532,1791,865 size=700x515
2026-12-03 15:11:09 UTC  CROP  P14 P14_c01.jpg scan_box=874,1198,1434,1309 size=700x139
2026-12-03 15:11:09 UTC  CROP  P15 P15_c01.jpg scan_box=952,1237,1482,1338 size=700x133
2026-12-03 15:11:09 UTC  CROP  P16 P16_c01.jpg scan_box=1379,1248,1690,1355 size=700x241
2026-12-03 15:11:09 UTC  CROP  P17 P17_c01.jpg scan_box=1074,1323,1467,1423 size=700x178
2026-12-03 15:11:10 UTC  CROP  P18 P18_c01.jpg scan_box=1608,1309,1784,1394 size=700x338
2026-12-03 15:11:10 UTC  CROP  P19 P19_c01.jpg scan_box=924,1419,1206,1527 size=700x268
2026-12-03 15:11:10 UTC  CROP  P20 P20_c01.jpg scan_box=1238,1379,1744,1533 size=700x213
2026-12-03 15:11:10 UTC  CROP  P21 P21_c01.jpg scan_box=709,1543,1513,1700 size=700x137
2026-12-03 15:11:11 UTC  CROP  P22 P22_c01.jpg scan_box=766,1758,1198,1883 size=700x203
2026-12-03 15:11:11 UTC  CROP  P24 P24_c01.jpg scan_box=1221,1861,1454,1959 size=700x294
2026-12-03 15:11:11 UTC  CROP  P26 P26_c01.jpg scan_box=703,1998,852,2097 size=700x465
2026-12-03 15:11:11 UTC  CROP  P27 P27_c01.jpg scan_box=1216,1978,1530,2082 size=700x232
2026-12-03 15:11:12 UTC  CROP  P28 P28_c01.jpg scan_box=938,2044,1124,2149 size=700x395
2026-12-03 15:11:12 UTC  CROP  P33 P33_c01.jpg scan_box=1325,783,1794,1047 size=700x394 on=G02
2026-12-03 15:11:12 UTC  CROP  P34 P34_c01.jpg scan_box=24,700,306,1062 size=545x700 on=page.jpg
2026-12-03 15:11:12 UTC  CROP  P35 P35_c01.jpg scan_box=37,1242,377,1746 size=472x700 on=M01
2026-12-03 15:11:13 UTC  CROP  P36 P36_c01.jpg scan_box=29,1744,357,2136 size=586x700 on=M01
2026-12-03 15:11:13 UTC  CROP  P37 P37_c01.jpg scan_box=124,1970,475,2221 size=700x501 on=G05
2026-12-03 15:12:52 UTC  READINGS  places=32 letters=63 seen_sha256=1c57b07eed5a1e8e35b267f6b28fdc7f79c319b4996921b66de9a44657ea9dff
2026-12-03 15:14:27 UTC  CROP  P03 P03_c01.jpg scan_box=657,130,871,204 size=700x242 on=G01
2026-12-03 15:14:27 UTC  CROP  P07 P07_c02.jpg scan_box=759,348,837,459 size=492x700 on=G02
2026-12-03 15:14:27 UTC  CROP  P12 P12_c02.jpg scan_box=1418,1008,1729,1100 size=700x207 on=G03
2026-12-03 15:14:28 UTC  CROP  P24 P24_c02.jpg scan_box=867,1847,1277,2008 size=700x275 on=G04
2026-12-03 15:14:28 UTC  CROP  P33 P33_c02.jpg scan_box=1371,145,1754,299 size=700x281 on=G01
2026-12-03 15:14:28 UTC  CROP  P35 P35_c02.jpg scan_box=972,887,1344,1066 size=700x337 on=G02
2026-12-03 15:14:28 UTC  CROP  P36 P36_c02.jpg scan_box=29,1518,366,1766 size=700x515 on=M01
2026-12-03 15:20:26 UTC  APPLY  places=32 changed=16 page_sha256=8365edabf0e36d2b2e0909286543d2414227d70bc1e9c45f4f4b92407385ba04 answers_sha256=8f630f87a7324f40b8183594a39e2240942eb7ca7147d396286a1dde6ef6f728 unknown_commands=0
2026-12-03 15:20:26 UTC  DONE  all conditions hold
2026-12-03 15:23:25 UTC  DONE  all conditions hold
```
