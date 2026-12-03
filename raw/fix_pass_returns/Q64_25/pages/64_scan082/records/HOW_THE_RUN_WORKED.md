# How the run worked: Q64_25_64_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_25_64_082

Page: cote 64, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:41 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=9
2026-12-03 15:37:24 UTC  CROP  P03 P03_c01.jpg scan_box=250,775,455,911 size=700x464
2026-12-03 15:37:25 UTC  CROP  P04 P04_c01.jpg scan_box=522,860,843,1108 size=700x541
2026-12-03 15:37:25 UTC  CROP  P04 P04_c02.jpg scan_box=852,836,991,971 size=700x680
2026-12-03 15:37:25 UTC  CROP  P04 P04_c03.jpg scan_box=980,860,1386,1032 size=700x297
2026-12-03 15:37:25 UTC  CROP  P06 P06_c01.jpg scan_box=1185,1030,1320,1171 size=670x700
2026-12-03 15:37:26 UTC  CROP  P07 P07_c01.jpg scan_box=991,1288,1278,1403 size=700x280
2026-12-03 15:37:26 UTC  CROP  P08 P08_c01.jpg scan_box=759,1574,922,1660 size=700x369
2026-12-03 15:37:27 UTC  CROP  P08 P08_c02.jpg scan_box=1189,1547,1568,1727 size=700x332 on=page.jpg
2026-12-03 15:37:28 UTC  CROP  P09 P09_c01.jpg scan_box=840,1907,1108,2033 size=700x329
2026-12-03 15:37:28 UTC  CROP  P09 P09_c02.jpg scan_box=661,2083,946,2203 size=700x295
2026-12-03 15:38:03 UTC  READINGS  places=6 letters=12 seen_sha256=abc68ae48095917634d721b0973bdc7b33494b1643f9cb216b54ff7fcc3a02de
2026-12-03 15:39:28 UTC  APPLY  places=6 changed=4 page_sha256=f02099f15c38bb2e348f6f4cd9f812571cef327e135cf625727ca99440475ccd answers_sha256=a25f729023d145b41260e7732a346bb660f5d9c903a26f0dbbf976b2b6d675c8 unknown_commands=0
2026-12-03 15:39:29 UTC  DONE  all conditions hold
2026-12-03 15:53:28 UTC  DONE  all conditions hold
2026-12-03 15:53:47 UTC  DONE  all conditions hold
```
