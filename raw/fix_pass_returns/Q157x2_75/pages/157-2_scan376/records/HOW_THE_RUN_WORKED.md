# How the run worked: Q157x2_75_157-2_376

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_75_157-2_376

Page: cote 157-2, scan 376. Written by tools/done.py from out/progress.log, 2026-12-03 16:22:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:18 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=16
2026-12-03 15:59:41 UTC  CROP  P01 P01_c01.jpg scan_box=1159,83,1330,189 size=700x434
2026-12-03 15:59:41 UTC  CROP  P02 P02_c01.jpg scan_box=1394,98,1517,170 size=700x410
2026-12-03 15:59:41 UTC  CROP  P03 P03_c01.jpg scan_box=741,184,898,277 size=700x415
2026-12-03 15:59:41 UTC  CROP  P05 P05_c01.jpg scan_box=843,377,1005,482 size=700x454
2026-12-03 15:59:41 UTC  CROP  P07 P07_c01.jpg scan_box=649,796,841,903 size=700x390
2026-12-03 15:59:41 UTC  CROP  P07 P07_c02.jpg scan_box=1052,785,1265,885 size=700x329
2026-12-03 15:59:42 UTC  CROP  P07 P07_c03.jpg scan_box=1322,761,1577,862 size=700x277
2026-12-03 15:59:42 UTC  CROP  P09 P09_c01.jpg scan_box=809,1058,922,1135 size=700x477
2026-12-03 15:59:42 UTC  CROP  P09 P09_c02.jpg scan_box=922,1027,1160,1162 size=700x397
2026-12-03 15:59:42 UTC  CROP  P10 P10_c01.jpg scan_box=1260,1154,1517,1261 size=700x291
2026-12-03 15:59:42 UTC  CROP  P12 P12_c01.jpg scan_box=488,1888,662,1946 size=700x233
2026-12-03 15:59:43 UTC  CROP  P13 P13_c01.jpg scan_box=873,1930,968,2038 size=616x700
2026-12-03 15:59:43 UTC  CROP  P13 P13_c02.jpg scan_box=1106,1918,1323,2012 size=700x303
2026-12-03 15:59:43 UTC  CROP  P16 P16_c01.jpg scan_box=429,2216,587,2298 size=700x363
2026-12-03 16:01:14 UTC  READINGS  places=10 letters=10 seen_sha256=265ea98ec815c5da91ed6ed67773f9add1502414792be19c288a79b153c69422
2026-12-03 16:02:58 UTC  CROP  X01 X01_c01.jpg scan_box=876,301,1100,377 size=700x238 on=G01
2026-12-03 16:02:58 UTC  CROP  X02 X02_c01.jpg scan_box=1036,1286,1558,1418 size=700x177 on=page.jpg
2026-12-03 16:03:38 UTC  CROP  X03 X03_c01.jpg scan_box=1140,1624,1578,1727 size=700x165 on=G03
2026-12-03 16:03:39 UTC  CROP  X04 X04_c01.jpg scan_box=1354,2035,1538,2099 size=700x243 on=G04
2026-12-03 16:04:46 UTC  APPLY  places=10 changed=14 page_sha256=821161e8021ce1488b9da74886238a60cfe182d1225d8d2ba620e0a4a37d1b42 answers_sha256=2334f586ee8ec8b5e5c7d068752aba6fd1aec0527d895379ded33b1b4284f181 unknown_commands=0
2026-12-03 16:04:46 UTC  DONE  all conditions hold
2026-12-03 16:16:06 UTC  DONE  all conditions hold
2026-12-03 16:22:10 UTC  DONE  all conditions hold
```
