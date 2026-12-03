# How the run worked: Q157x2_62_157-2_309

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_62_157-2_309

Page: cote 157-2, scan 309. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:19 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=12
2026-12-03 15:58:23 UTC  CROP  P01 P01_c01.jpg scan_box=518,24,603,119 size=626x700
2026-12-03 15:58:23 UTC  CROP  P01 P01_c02.jpg scan_box=780,28,866,116 size=684x700
2026-12-03 15:58:23 UTC  CROP  P01 P01_c03.jpg scan_box=1382,17,1497,106 size=700x542
2026-12-03 15:58:23 UTC  CROP  P02 P02_c01.jpg scan_box=287,144,546,220 size=700x205
2026-12-03 15:58:24 UTC  CROP  P03 P03_c01.jpg scan_box=696,127,844,245 size=700x558
2026-12-03 15:58:24 UTC  CROP  P04 P04_c01.jpg scan_box=1453,145,1587,240 size=700x496
2026-12-03 15:58:24 UTC  CROP  P05 P05_c01.jpg scan_box=1169,463,1359,546 size=700x306
2026-12-03 15:58:24 UTC  CROP  P06 P06_c01.jpg scan_box=1397,453,1600,544 size=700x314
2026-12-03 15:58:24 UTC  CROP  P07 P07_c01.jpg scan_box=549,566,918,660 size=700x178
2026-12-03 15:58:25 UTC  CROP  P07 P07_c02.jpg scan_box=754,654,922,760 size=700x442
2026-12-03 15:58:25 UTC  CROP  P08 P08_c01.jpg scan_box=534,1024,774,1114 size=700x262
2026-12-03 15:58:25 UTC  CROP  P09 P09_c01.jpg scan_box=1177,1012,1287,1112 size=700x636
2026-12-03 15:58:25 UTC  CROP  P10 P10_c01.jpg scan_box=950,1137,1216,1244 size=700x282
2026-12-03 15:58:26 UTC  CROP  P11 P11_c01.jpg scan_box=713,1802,776,1876 size=596x700
2026-12-03 15:58:26 UTC  CROP  P12 P12_c01.jpg scan_box=889,2064,1157,2148 size=700x219
2026-12-03 16:00:05 UTC  READINGS  places=12 letters=12 seen_sha256=316adafbf2e925a59d3934f88339e5b4bd6fcd1d5dc426c0faaf74cee67340ea
2026-12-03 16:01:05 UTC  CROP  X01 X01_c01.jpg scan_box=1541,876,1652,940 size=700x404 on=G03
2026-12-03 16:02:19 UTC  APPLY  places=12 changed=9 page_sha256=aa350005ac280f70e794b86d2efc1bdc9039346d15d8afc626671dd9314aa48f answers_sha256=70391b5ed43a991d0a25841d17e6a7a428e3a01946e3a342d79d86e549db94d6 unknown_commands=0
2026-12-03 16:02:19 UTC  DONE  all conditions hold
```
