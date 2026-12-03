# How the run worked: Q137_05_137_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_05_137_019

Page: cote 137, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 12:05:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:59:17 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=23
2026-12-03 12:00:19 UTC  CROP  P01 P01_c01.jpg scan_box=868,72,1128,132 size=700x162
2026-12-03 12:00:19 UTC  CROP  P02 P02_c01.jpg scan_box=1252,66,1380,129 size=700x345
2026-12-03 12:00:19 UTC  CROP  P03 P03_c01.jpg scan_box=494,131,706,211 size=700x264
2026-12-03 12:00:20 UTC  CROP  P04 P04_c01.jpg scan_box=930,110,1389,198 size=700x134
2026-12-03 12:00:20 UTC  CROP  P05 P05_c01.jpg scan_box=596,222,887,349 size=700x305
2026-12-03 12:00:20 UTC  CROP  P06 P06_c01.jpg scan_box=385,536,563,634 size=700x385
2026-12-03 12:00:20 UTC  CROP  P06 P06_c02.jpg scan_box=637,520,1067,640 size=700x195
2026-12-03 12:00:20 UTC  CROP  P07 P07_c01.jpg scan_box=282,890,522,973 size=700x242
2026-12-03 12:00:20 UTC  CROP  P08 P08_c01.jpg scan_box=724,891,865,958 size=700x333
2026-12-03 12:00:20 UTC  CROP  P09 P09_c01.jpg scan_box=533,1033,962,1167 size=700x219
2026-12-03 12:00:21 UTC  CROP  P09 P09_c02.jpg scan_box=960,1000,1488,1182 size=700x241 on=page.jpg
2026-12-03 12:00:21 UTC  CROP  P10 P10_c01.jpg scan_box=254,1211,510,1333 size=700x334 on=page.jpg
2026-12-03 12:00:21 UTC  CROP  P11 P11_c01.jpg scan_box=1149,1272,1287,1363 size=700x462
2026-12-03 12:00:21 UTC  CROP  P12 P12_c01.jpg scan_box=1137,1373,1225,1452 size=700x628
2026-12-03 12:00:21 UTC  CROP  P13 P13_c01.jpg scan_box=688,1492,923,1575 size=700x247
2026-12-03 12:00:21 UTC  CROP  P14 P14_c01.jpg scan_box=572,1562,1000,1679 size=700x191
2026-12-03 12:00:22 UTC  CROP  P14 P14_c02.jpg scan_box=1067,1560,1358,1689 size=700x310
2026-12-03 12:00:22 UTC  CROP  P15 P15_c01.jpg scan_box=297,1672,522,1777 size=700x327
2026-12-03 12:00:22 UTC  CROP  P16 P16_c01.jpg scan_box=508,1702,588,1769 size=700x586
2026-12-03 12:00:22 UTC  CROP  P17 P17_c01.jpg scan_box=585,1657,1050,1761 size=700x157
2026-12-03 12:00:22 UTC  CROP  P18 P18_c01.jpg scan_box=1191,1679,1509,1764 size=700x187
2026-12-03 12:00:22 UTC  CROP  P19 P19_c01.jpg scan_box=1234,1772,1509,1847 size=700x191
2026-12-03 12:00:22 UTC  CROP  P20 P20_c01.jpg scan_box=729,1866,822,1948 size=700x617
2026-12-03 12:00:23 UTC  CROP  P21 P21_c01.jpg scan_box=307,2007,509,2085 size=700x270
2026-12-03 12:00:23 UTC  CROP  P22 P22_c01.jpg scan_box=303,2085,562,2173 size=700x238
2026-12-03 12:00:23 UTC  CROP  P23 P23_c01.jpg scan_box=1015,2075,1396,2183 size=700x198
2026-12-03 12:00:23 UTC  CROP  P23 P23_c02.jpg scan_box=1150,2160,1450,2226 size=700x154
2026-12-03 12:01:32 UTC  CROP  P21 P21_c02.jpg scan_box=316,2015,504,2100 size=700x316 on=G05
2026-12-03 12:02:14 UTC  READINGS  places=22 letters=44 seen_sha256=f5096c5bd8f9a4ccb2ef904ce7affc74e860d878e8ee40dca98e49ea7ba945e6
2026-12-03 12:03:37 UTC  CROP  X01 X01_c01.jpg scan_box=566,1305,757,1373 size=700x249 on=G03
2026-12-03 12:05:18 UTC  APPLY  places=22 changed=14 page_sha256=de600dd2107a494d73febc080a10812eb7ab39216a5fd0fa8843c6bb81929032 answers_sha256=a3b20e4e175382aa74ced44457ae9340140a187e2ceec294e56e68e9b986f17a unknown_commands=0
2026-12-03 12:05:18 UTC  DONE  all conditions hold
```
