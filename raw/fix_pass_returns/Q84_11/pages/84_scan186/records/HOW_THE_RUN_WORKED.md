# How the run worked: Q84_11_84_186

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_11_84_186

Page: cote 84, scan 186. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:30:28 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=12
2026-12-02 11:31:44 UTC  CROP  P01 P01_c01.jpg scan_box=206,43,607,124 size=700x141
2026-12-02 11:31:44 UTC  CROP  P01 P01_c02.jpg scan_box=283,190,639,270 size=700x157
2026-12-02 11:31:44 UTC  CROP  P02 P02_c01.jpg scan_box=407,305,691,381 size=700x187
2026-12-02 11:31:44 UTC  CROP  P02 P02_c02.jpg scan_box=283,430,946,511 size=700x86
2026-12-02 11:31:44 UTC  CROP  P03 P03_c01.jpg scan_box=655,487,1157,566 size=700x110 on=G01
2026-12-02 11:31:45 UTC  CROP  P03 P03_c02.jpg scan_box=623,807,938,873 size=700x147
2026-12-02 11:31:45 UTC  CROP  P03 P03_c03.jpg scan_box=31,850,185,919 size=700x314
2026-12-02 11:31:45 UTC  CROP  P04 P04_c01.jpg scan_box=185,1000,395,1166 size=700x553 on=G03
2026-12-02 11:31:45 UTC  CROP  P05 P05_c01.jpg scan_box=543,993,776,1081 size=700x264
2026-12-02 11:31:45 UTC  CROP  P05 P05_c02.jpg scan_box=863,946,1214,1065 size=700x237
2026-12-02 11:31:45 UTC  CROP  P08 P08_c01.jpg scan_box=177,1371,539,1463 size=700x178
2026-12-02 11:31:46 UTC  CROP  P08 P08_c02.jpg scan_box=596,1361,1117,1466 size=700x141
2026-12-02 11:31:46 UTC  CROP  P09 P09_c01.jpg scan_box=759,1492,975,1560 size=700x220
2026-12-02 11:31:46 UTC  CROP  P09 P09_c02.jpg scan_box=1014,1494,1225,1620 size=700x418
2026-12-02 11:31:46 UTC  CROP  P10 P10_c01.jpg scan_box=589,1624,919,1699 size=700x159
2026-12-02 11:31:46 UTC  CROP  P12 P12_c01.jpg scan_box=843,1819,1275,1951 size=700x214
2026-12-02 11:31:46 UTC  CROP  P12 P12_c02.jpg scan_box=711,2016,1106,2173 size=700x278
2026-12-02 11:31:47 UTC  CROP  P14 P14_c01.jpg scan_box=62,1006,145,1082 size=700x641 on=G03
2026-12-02 11:31:47 UTC  CROP  P17 P17_c01.jpg scan_box=1342,1115,1603,1284 size=700x453
2026-12-02 11:32:44 UTC  READINGS  places=11 letters=20 seen_sha256=473d2725f6d7e4f4d3503ed7d3b26c366950eea356014c852d7af1d723df4608
2026-12-02 11:34:30 UTC  CROP  P12 P12_c03.jpg scan_box=270,1855,686,1950 size=700x160
2026-12-02 11:36:17 UTC  APPLY  places=11 changed=8 page_sha256=555ac9d3fb8435e8550863cfdde383753cef88f1c56e263d997776e29f4876ac answers_sha256=3653e6e554aa877185c32528ada08aab725edd1c65dfc32c9c750b363f3a93e8 unknown_commands=0
2026-12-02 11:36:18 UTC  DONE  all conditions hold
2026-12-02 12:10:44 UTC  DONE  all conditions hold
```
