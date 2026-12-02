# How the run worked: Q58_07_58_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_07_58_003

Page: cote 58, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:46 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=34
2026-12-02 08:51:44 UTC  CROP  P01 P01_c01.jpg scan_box=219,23,831,93 size=700x80
2026-12-02 08:51:44 UTC  CROP  P02 P02_c01.jpg scan_box=1246,23,1581,217 size=700x405
2026-12-02 08:51:44 UTC  CROP  P06 P06_c01.jpg scan_box=583,340,841,430 size=700x244
2026-12-02 08:51:44 UTC  CROP  P07 P07_c01.jpg scan_box=1180,336,1642,452 size=700x176
2026-12-02 08:51:45 UTC  CROP  P08 P08_c01.jpg scan_box=1227,419,1373,466 size=700x225 on=G02
2026-12-02 08:51:45 UTC  CROP  P09 P09_c01.jpg scan_box=1457,416,1654,499 size=700x295
2026-12-02 08:51:45 UTC  CROP  P10 P10_c01.jpg scan_box=572,482,1057,548 size=700x95
2026-12-02 08:51:45 UTC  CROP  P11 P11_c01.jpg scan_box=1122,483,1414,554 size=700x170
2026-12-02 08:51:45 UTC  CROP  P12 P12_c01.jpg scan_box=296,534,791,584 size=700x71
2026-12-02 08:51:45 UTC  CROP  P15 P15_c01.jpg scan_box=816,818,1533,890 size=700x70
2026-12-02 08:51:46 UTC  CROP  P16 P16_c01.jpg scan_box=1334,712,1643,881 size=700x383
2026-12-02 08:51:46 UTC  CROP  P18 P18_c01.jpg scan_box=83,1044,345,1262 size=700x582
2026-12-02 08:51:46 UTC  CROP  P19 P19_c01.jpg scan_box=792,990,1355,1090 size=700x124
2026-12-02 08:51:46 UTC  CROP  P23 P23_c01.jpg scan_box=418,1418,531,1485 size=700x415
2026-12-02 08:51:46 UTC  CROP  P24 P24_c01.jpg scan_box=511,1416,654,1489 size=700x357
2026-12-02 08:51:46 UTC  CROP  P26 P26_c01.jpg scan_box=517,1612,747,1681 size=700x210
2026-12-02 08:51:46 UTC  CROP  P29 P29_c01.jpg scan_box=458,1795,681,1868 size=700x229
2026-12-02 08:51:47 UTC  CROP  P30 P30_c01.jpg scan_box=822,1878,1277,1952 size=700x114 on=G06
2026-12-02 08:51:47 UTC  CROP  P31 P31_c01.jpg scan_box=1493,1957,1577,2031 size=700x617
2026-12-02 08:51:47 UTC  CROP  P32 P32_c01.jpg scan_box=474,2090,572,2153 size=700x450
2026-12-02 08:51:47 UTC  CROP  P34 P34_c01.jpg scan_box=1249,2080,1429,2141 size=700x237
2026-12-02 08:51:47 UTC  CROP  P35 P35_c01.jpg scan_box=206,11,850,111 size=700x109
2026-12-02 08:51:47 UTC  CROP  P36 P36_c01.jpg scan_box=53,1000,410,1280 size=700x549
2026-12-02 08:51:48 UTC  CROP  P37 P37_c01.jpg scan_box=15,2046,122,2146 size=700x654
2026-12-02 08:52:50 UTC  CROP  P07 P07_c02.jpg scan_box=300,404,909,462 size=700x67 on=G02
2026-12-02 08:52:50 UTC  CROP  P11 P11_c02.jpg scan_box=1382,482,1626,554 size=700x207
2026-12-02 08:53:46 UTC  READINGS  places=26 letters=52 seen_sha256=214b7eb149f0e24c2539b94524502726027c816ebf04c39431c76ed3508af287
2026-12-02 08:55:27 UTC  CROP  P35 P35_c02.jpg scan_box=1338,22,1577,131 size=700x319 on=G01
2026-12-02 08:55:27 UTC  CROP  P36 P36_c02.jpg scan_box=1338,710,1618,830 size=700x300 on=G03
2026-12-02 08:55:27 UTC  CROP  P37 P37_c02.jpg scan_box=81,1041,352,1265 size=700x579 on=G04
2026-12-02 08:57:43 UTC  APPLY  places=26 changed=7 page_sha256=f4558207adcfc48d60c0ef9874dd58357f417547e3b973b2d9fabe09a0834244 answers_sha256=3a62eea39b9f351cc8fd775662d9b0708d97bc14dca7e1684ff4c7c5eb019177 unknown_commands=0
2026-12-02 08:57:43 UTC  DONE  all conditions hold
2026-12-02 09:34:02 UTC  DONE  all conditions hold
```
