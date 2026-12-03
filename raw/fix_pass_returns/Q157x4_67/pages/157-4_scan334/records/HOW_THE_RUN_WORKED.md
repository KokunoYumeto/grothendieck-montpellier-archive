# How the run worked: Q157x4_67_157-4_334

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_67_157-4_334

Page: cote 157-4, scan 334. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:44 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=21
2026-12-03 15:22:34 UTC  CROP  P02 P02_c01.jpg scan_box=226,315,572,422 size=700x216
2026-12-03 15:22:35 UTC  CROP  P03 P03_c01.jpg scan_box=759,407,929,504 size=700x399
2026-12-03 15:22:35 UTC  CROP  P04 P04_c01.jpg scan_box=1351,397,1640,493 size=700x233
2026-12-03 15:22:35 UTC  CROP  P05 P05_c01.jpg scan_box=942,617,1361,764 size=700x246
2026-12-03 15:22:36 UTC  CROP  P07 P07_c01.jpg scan_box=1071,761,1356,844 size=700x204
2026-12-03 15:22:36 UTC  CROP  P09 P09_c01.jpg scan_box=1113,891,1238,975 size=700x470
2026-12-03 15:22:36 UTC  CROP  P13 P13_c01.jpg scan_box=683,1324,903,1391 size=700x213
2026-12-03 15:22:37 UTC  CROP  P14 P14_c01.jpg scan_box=498,1389,958,1488 size=700x151
2026-12-03 15:22:37 UTC  CROP  P14 P14_c02.jpg scan_box=1114,1462,1679,1586 size=700x154
2026-12-03 15:22:37 UTC  CROP  P15 P15_c01.jpg scan_box=848,1568,1440,1658 size=700x106
2026-12-03 15:22:37 UTC  CROP  P18 P18_c01.jpg scan_box=406,1835,760,1907 size=700x142
2026-12-03 15:22:38 UTC  CROP  P19 P19_c01.jpg scan_box=461,1919,684,2020 size=700x317 on=G04
2026-12-03 15:22:38 UTC  CROP  P20 P20_c01.jpg scan_box=505,1935,1032,2179 size=700x324
2026-12-03 15:22:38 UTC  CROP  P21 P21_c01.jpg scan_box=832,2143,1227,2239 size=700x170
2026-12-03 15:22:38 UTC  CROP  P22 P22_c01.jpg scan_box=29,1689,310,2121 size=455x700 on=G03
2026-12-03 15:22:39 UTC  CROP  P22 P22_c02.jpg scan_box=160,1464,456,1755 size=700x688 on=G03
2026-12-03 15:24:45 UTC  READINGS  places=14 letters=14 seen_sha256=82c8725c07785da67f599e40f2c75067ffb81ddc3b6b5e343bf467ada3b862de
2026-12-03 15:26:01 UTC  CROP  P15 P15_c02.jpg scan_box=1163,1630,1665,1767 size=700x191
2026-12-03 15:28:59 UTC  APPLY  places=14 changed=10 page_sha256=a1b7272d9cda76cdaf1263a066a1268b6aa5545c0e296fa8b5caab72758fca0b answers_sha256=669528b8bef7631d7e7cd891174d05767f3c9bb18b8ea249cb5e37969554cb21 unknown_commands=0
2026-12-03 15:29:00 UTC  DONE  all conditions hold
```
