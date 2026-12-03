# How the run worked: Q29_22_29_152

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_22_29_152

Page: cote 29, scan 152. Written by tools/done.py from out/progress.log, 2026-12-03 20:49:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 2 |

| decided by | places |
|---|---|
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:39:52 UTC  PLACES  places=8 pictures=2 his=1 placed_by_map=1
2026-12-03 20:40:07 UTC  CROP  P01 P01_c01.jpg scan_box=214,221,737,480 size=700x347
2026-12-03 20:40:07 UTC  CROP  P01 P01_c02.jpg scan_box=721,183,1240,398 size=700x290
2026-12-03 20:40:07 UTC  CROP  P01 P01_c03.jpg scan_box=1023,373,1637,562 size=700x215
2026-12-03 20:40:07 UTC  CROP  P01 P01_c04.jpg scan_box=879,558,1531,704 size=700x157
2026-12-03 20:40:07 UTC  CROP  P01 P01_c05.jpg scan_box=238,822,729,1147 size=700x463
2026-12-03 20:40:07 UTC  CROP  P01 P01_c06.jpg scan_box=913,1047,1469,1306 size=700x326
2026-12-03 20:40:07 UTC  CROP  P01 P01_c07.jpg scan_box=296,1359,767,1676 size=700x471
2026-12-03 20:40:07 UTC  CROP  P01 P01_c08.jpg scan_box=939,1357,1423,1530 size=700x250
2026-12-03 20:40:08 UTC  CROP  P01 P01_c09.jpg scan_box=118,1700,611,1997 size=700x422
2026-12-03 20:40:08 UTC  CROP  P02 P02_c01.jpg scan_box=1289,117,1677,368 size=700x453
2026-12-03 20:40:17 UTC  CROP  P03 P03_c01.jpg scan_box=1327,379,1639,513 size=700x301
2026-12-03 20:40:17 UTC  CROP  P04 P04_c01.jpg scan_box=53,554,247,657 size=700x372
2026-12-03 20:40:17 UTC  CROP  P05 P05_c01.jpg scan_box=467,637,886,809 size=700x287
2026-12-03 20:40:17 UTC  CROP  P06 P06_c01.jpg scan_box=87,1010,267,1097 size=700x338
2026-12-03 20:40:17 UTC  CROP  P07 P07_c01.jpg scan_box=87,1074,275,1171 size=700x361
2026-12-03 20:40:17 UTC  CROP  P08 P08_c01.jpg scan_box=96,1132,275,1222 size=700x352
2026-12-03 20:40:37 UTC  READINGS  places=8 letters=16 seen_sha256=97f6c044512e6aeee0f8b5f40565b8c2e15004a6dbd6a692d1c77d51fa85609f
2026-12-03 20:41:42 UTC  APPLY-STOPPED  rows P01 and P06 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:41:55 UTC  APPLY  places=8 changed=1 page_sha256=f03806bbd91b52ada14b411d9caf9465ed3273025119a57e6304d49fb93839d6 answers_sha256=04976d18777c6f7aea5a9c7cd52c0b6c376d275af69f3e00c8f3444eac96f94a unknown_commands=0
2026-12-03 20:41:55 UTC  DONE  all conditions hold
2026-12-03 20:49:43 UTC  DONE  all conditions hold
```
