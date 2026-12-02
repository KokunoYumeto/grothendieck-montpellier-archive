# How the run worked: Q97_02_97_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q97_02_97_018

Page: cote 97, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 19:51:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: P11 (none (G05 x1.00)).

## The log

```
2026-12-02 19:39:27 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=12
2026-12-02 19:41:04 UTC  CROP  P02 P02_c01.jpg scan_box=426,400,585,500 size=700x440
2026-12-02 19:41:04 UTC  CROP  P02 P02_c02.jpg scan_box=1085,468,1354,575 size=700x278
2026-12-02 19:41:05 UTC  CROP  P02 P02_c03.jpg scan_box=1421,474,1525,545 size=700x478
2026-12-02 19:41:05 UTC  CROP  P03 P03_c01.jpg scan_box=701,932,834,1000 size=700x358
2026-12-02 19:41:05 UTC  CROP  P03 P03_c02.jpg scan_box=1254,684,1493,794 size=700x322
2026-12-02 19:41:06 UTC  CROP  P05 P05_c01.jpg scan_box=207,1276,608,1338 size=700x108
2026-12-02 19:41:07 UTC  CROP  P06 P06_c01.jpg scan_box=256,1331,402,1387 size=700x268
2026-12-02 19:41:07 UTC  CROP  P07 P07_c01.jpg scan_box=1036,1327,1185,1395 size=700x319 on=G05
2026-12-02 19:41:07 UTC  CROP  P09 P09_c01.jpg scan_box=451,1491,855,1579 size=700x152
2026-12-02 19:41:08 UTC  CROP  P10 P10_c01.jpg scan_box=1191,1465,1304,1527 size=700x384
2026-12-02 19:44:04 UTC  READINGS  places=9 letters=18 seen_sha256=e1555f17c3c3971550a5c19d7ce65285a2190855b2948f4f8a6569f626e9f370
2026-12-02 19:44:33 UTC  CROP  P03 P03_c03.jpg scan_box=384,732,502,817 size=700x504
2026-12-02 19:44:33 UTC  CROP  P03 P03_c04.jpg scan_box=443,931,548,1006 size=700x500 on=G04
2026-12-02 19:48:05 UTC  CROP  X01 X01_c01.jpg scan_box=129,1696,416,2013 size=634x700 on=page.jpg
2026-12-02 19:51:10 UTC  APPLY  places=9 changed=6 page_sha256=546d403472279b5af1cb640687426104d26ea35c315eec245fcf5fad2150eacd answers_sha256=6c4887a22156209e37d5c69ad1c13019ca085a3e04cf94afb36946d4da22c538 unknown_commands=0
2026-12-02 19:51:11 UTC  DONE  all conditions hold
2026-12-02 19:51:41 UTC  DONE  all conditions hold
```
