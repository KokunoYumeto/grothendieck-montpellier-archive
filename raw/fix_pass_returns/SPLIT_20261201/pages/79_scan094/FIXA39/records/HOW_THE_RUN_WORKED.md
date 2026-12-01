# How the run worked: FIXA39_79_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA39_79_094

Page: cote 79, scan 94. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:08:47 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=18
2026-12-01 15:09:19 UTC  CROP  P02 P02_c01.jpg scan_box=326,149,531,262 size=700x386
2026-12-01 15:09:19 UTC  CROP  P02 P02_c02.jpg scan_box=1103,64,1301,155 size=700x322
2026-12-01 15:09:20 UTC  CROP  P03 P03_c01.jpg scan_box=633,464,989,583 size=700x234
2026-12-01 15:09:20 UTC  CROP  P04 P04_c01.jpg scan_box=1258,574,1636,732 size=700x293
2026-12-01 15:09:20 UTC  CROP  P04 P04_c02.jpg scan_box=221,605,631,748 size=700x244
2026-12-01 15:09:20 UTC  CROP  P05 P05_c01.jpg scan_box=1084,919,1378,1092 size=700x412
2026-12-01 15:09:20 UTC  CROP  P05 P05_c02.jpg scan_box=1391,896,1674,997 size=700x250
2026-12-01 15:09:20 UTC  CROP  P06 P06_c01.jpg scan_box=1099,1110,1634,1285 size=700x229
2026-12-01 15:09:20 UTC  CROP  P07 P07_c01.jpg scan_box=518,1320,946,1428 size=700x177
2026-12-01 15:09:20 UTC  CROP  P07 P07_c02.jpg scan_box=1243,1244,1621,1373 size=700x239
2026-12-01 15:09:20 UTC  CROP  P08 P08_c01.jpg scan_box=434,1508,669,1588 size=700x238
2026-12-01 15:09:20 UTC  CROP  P09 P09_c01.jpg scan_box=959,1485,1455,1582 size=700x137
2026-12-01 15:09:20 UTC  CROP  P10 P10_c01.jpg scan_box=644,1608,914,1705 size=700x251
2026-12-01 15:09:20 UTC  CROP  P10 P10_c02.jpg scan_box=1059,1580,1372,1677 size=700x217
2026-12-01 15:09:20 UTC  CROP  P11 P11_c01.jpg scan_box=992,1814,1371,1949 size=700x249
2026-12-01 15:09:20 UTC  CROP  P11 P11_c02.jpg scan_box=665,1971,950,2102 size=700x322
2026-12-01 15:09:20 UTC  CROP  P12 P12_c01.jpg scan_box=621,2122,804,2202 size=700x306
2026-12-01 15:09:20 UTC  CROP  P13 P13_c01.jpg scan_box=1330,2042,1441,2139 size=700x612
2026-12-01 15:09:20 UTC  CROP  P15 P15_c01.jpg scan_box=1342,2099,1584,2184 size=700x246
2026-12-01 15:09:20 UTC  CROP  P16 P16_c01.jpg scan_box=1022,2205,1177,2299 size=700x425
2026-12-01 15:09:20 UTC  CROP  P18 P18_c01.jpg scan_box=325,2295,464,2348 size=700x267
2026-12-01 15:10:09 UTC  READINGS  places=18 letters=32 seen_sha256=b595581fdac25b3c577dc01d6fa379306bd2dd04ce50ec92c196ffbc3f4f4f96
2026-12-01 15:10:26 UTC  CROP  P02 P02_c03.jpg scan_box=674,146,1074,261 size=700x201
2026-12-01 15:10:26 UTC  CROP  P04 P04_c03.jpg scan_box=828,598,1013,720 size=700x462
2026-12-01 15:10:26 UTC  CROP  P10 P10_c03.jpg scan_box=736,1607,802,1654 size=700x498
2026-12-01 15:10:26 UTC  CROP  P08 P08_c02.jpg scan_box=331,1447,668,1645 size=700x411
2026-12-01 15:10:26 UTC  CROP  P14 P14_c01.jpg scan_box=1423,2059,1548,2126 size=700x375
2026-12-01 15:10:26 UTC  CROP  P14 P14_c02.jpg scan_box=336,2202,648,2276 size=700x166
2026-12-01 15:10:26 UTC  CROP  P17 P17_c01.jpg scan_box=1248,2202,1518,2295 size=700x241
2026-12-01 15:10:26 UTC  CROP  P15 P15_c02.jpg scan_box=1325,2093,1620,2204 size=700x263
2026-12-01 15:10:27 UTC  CROP  P11 P11_c03.jpg scan_box=663,1959,972,2093 size=700x304
2026-12-01 15:11:50 UTC  APPLY  places=18 changed=8 page_sha256=1def83a2c6527c206cf835a6b342e644f52d64c26515cc49d6b4681707c158cc answers_sha256=c67a773c451a475f1603e26c4794f1311e35c3fb4dd1bf3f30d042f465578931 unknown_commands=0
2026-12-01 15:11:50 UTC  DONE  all conditions hold
2026-12-01 15:43:49 UTC  DONE  all conditions hold
2026-12-01 15:45:49 UTC  DONE  all conditions hold
```
