# How the run worked: R83_06_83_091

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R83_06_83_091

Page: cote 83, scan 91. Written by tools/done.py from out/progress.log, 2026-12-01 18:19:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:48:34 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-01 17:49:43 UTC  CROP  P01 P01_c01.jpg scan_box=1179,49,1446,179 size=700x341
2026-12-01 17:49:44 UTC  CROP  P02 P02_c01.jpg scan_box=502,203,584,272 size=700x589
2026-12-01 17:49:44 UTC  CROP  P02 P02_c02.jpg scan_box=875,198,934,269 size=582x700
2026-12-01 17:49:44 UTC  CROP  P02 P02_c03.jpg scan_box=1296,257,1493,331 size=700x263
2026-12-01 17:49:45 UTC  CROP  P03 P03_c01.jpg scan_box=556,349,752,425 size=700x271
2026-12-01 17:49:45 UTC  CROP  P05 P05_c01.jpg scan_box=277,788,510,895 size=700x321
2026-12-01 17:49:46 UTC  CROP  P08 P08_c01.jpg scan_box=1295,823,1469,907 size=700x338
2026-12-01 17:49:46 UTC  CROP  P08 P08_c02.jpg scan_box=1119,943,1261,1017 size=700x365
2026-12-01 17:49:46 UTC  CROP  P09 P09_c01.jpg scan_box=277,1122,906,1241 size=700x132
2026-12-01 17:49:47 UTC  CROP  P10 P10_c01.jpg scan_box=1374,1128,1661,1204 size=700x185
2026-12-01 17:49:47 UTC  CROP  P13 P13_c01.jpg scan_box=1393,1269,1594,1366 size=700x338
2026-12-01 17:49:47 UTC  CROP  P14 P14_c01.jpg scan_box=298,1511,670,1619 size=700x203
2026-12-01 17:49:48 UTC  CROP  P21 P21_c01.jpg scan_box=1025,2079,1382,2156 size=700x151
2026-12-01 17:50:41 UTC  READINGS  places=12 letters=24 seen_sha256=ab2188e19744f6d42dd212d9f041a3ad20344ac9594794b945857db68396774a
2026-12-01 17:51:44 UTC  CROP  P21 P21_c02.jpg scan_box=302,2256,1000,2360 size=700x104 on=page.jpg
2026-12-01 17:52:25 UTC  APPLY  places=12 changed=2 page_sha256=da392aa8e84feec93325557b11fbcb7b82ab15d39a2a94fb7adef463e9b49a0b answers_sha256=6e1bea7bbc44fcb8c1a03fafd67c0fd2cea26d5959d25ef479334ca729b2ebeb unknown_commands=0
2026-12-01 17:52:25 UTC  DONE  all conditions hold
2026-12-01 18:18:42 UTC  READINGS  places=12 letters=24 seen_sha256=788e35e268fdce57fe13a5247f2b5f5f23a9272c755789a0d1a1df9a9ef81251
2026-12-01 18:18:42 UTC  APPLY  places=12 changed=2 page_sha256=da392aa8e84feec93325557b11fbcb7b82ab15d39a2a94fb7adef463e9b49a0b answers_sha256=6e1bea7bbc44fcb8c1a03fafd67c0fd2cea26d5959d25ef479334ca729b2ebeb unknown_commands=0
2026-12-01 18:19:39 UTC  DONE  all conditions hold
```
