# How the run worked: R77_09_77_110

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R77_09_77_110

Page: cote 77, scan 110. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:53:18 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-01 17:53:53 UTC  CROP  P01 P01_c01.jpg scan_box=389,184,641,249 size=700x181
2026-12-01 17:53:53 UTC  CROP  P03 P03_c01.jpg scan_box=493,254,674,341 size=700x336
2026-12-01 17:53:53 UTC  CROP  P04 P04_c01.jpg scan_box=802,263,946,331 size=700x331
2026-12-01 17:53:54 UTC  CROP  P05 P05_c01.jpg scan_box=1426,261,1655,334 size=700x223
2026-12-01 17:53:54 UTC  CROP  P07 P07_c01.jpg scan_box=286,563,783,657 size=700x132
2026-12-01 17:53:54 UTC  CROP  P08 P08_c01.jpg scan_box=307,649,431,714 size=700x367
2026-12-01 17:53:54 UTC  CROP  P10 P10_c01.jpg scan_box=290,1019,818,1183 size=700x217
2026-12-01 17:53:59 UTC  CROP  P12 P12_c01.jpg scan_box=652,1134,797,1220 size=700x415
2026-12-01 17:54:01 UTC  CROP  P13 P13_c01.jpg scan_box=618,1224,939,1321 size=700x212
2026-12-01 17:54:02 UTC  CROP  P14 P14_c01.jpg scan_box=274,1350,633,1467 size=700x228
2026-12-01 17:54:02 UTC  CROP  P16 P16_c01.jpg scan_box=276,1459,526,1530 size=700x199
2026-12-01 17:54:03 UTC  CROP  P16 P16_c02.jpg scan_box=267,1698,911,1982 size=700x309 on=page.jpg
2026-12-01 17:54:03 UTC  CROP  P16 P16_c03.jpg scan_box=843,1642,1659,1982 size=700x292 on=page.jpg
2026-12-01 17:54:41 UTC  READINGS  places=11 letters=21 seen_sha256=8ee34d19ba063806fa7b9d7efecb1bb99f6b7392b91fa2e02dee53f51247322d
2026-12-01 17:55:36 UTC  APPLY  places=11 changed=1 page_sha256=204296ff0344b4ae1865519c6883858faa730f195ff4c22935bff8b7e090bc46 answers_sha256=5e0b727e02fb058dec5447d62a9904d78bfabb0bcd92d1d37a7cb06c1344c14f unknown_commands=0
2026-12-01 17:55:37 UTC  DONE  all conditions hold
2026-12-01 18:06:48 UTC  DONE  all conditions hold
2026-12-01 18:08:19 UTC  READINGS  places=11 letters=21 seen_sha256=5659c0bc1a8c4802c52ead037b027f21e5af4ca4a9c69042c124465960e3c59d
2026-12-01 18:08:19 UTC  APPLY  places=11 changed=1 page_sha256=204296ff0344b4ae1865519c6883858faa730f195ff4c22935bff8b7e090bc46 answers_sha256=5e0b727e02fb058dec5447d62a9904d78bfabb0bcd92d1d37a7cb06c1344c14f unknown_commands=0
2026-12-01 18:08:21 UTC  DONE  all conditions hold
```
