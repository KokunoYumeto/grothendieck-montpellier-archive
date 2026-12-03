# How the run worked: Q29_26_29_176

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_26_29_176

Page: cote 29, scan 176. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:19 UTC  PLACES  places=11 pictures=4 his=7 placed_by_map=7
2026-12-03 16:00:02 UTC  CROP  P01 P01_c01.jpg scan_box=328,21,415,99 size=700x628
2026-12-03 16:00:02 UTC  CROP  P01 P01_c02.jpg scan_box=308,137,494,267 size=700x489
2026-12-03 16:00:02 UTC  CROP  P01 P01_c03.jpg scan_box=203,121,277,219 size=529x700
2026-12-03 16:00:02 UTC  CROP  P02 P02_c01.jpg scan_box=281,418,536,504 size=700x236
2026-12-03 16:00:02 UTC  CROP  P02 P02_c02.jpg scan_box=529,416,788,507 size=700x246
2026-12-03 16:00:03 UTC  CROP  P02 P02_c03.jpg scan_box=853,429,1079,520 size=700x282
2026-12-03 16:00:03 UTC  CROP  P03 P03_c01.jpg scan_box=512,688,745,788 size=700x300 on=G02
2026-12-03 16:00:03 UTC  CROP  P03 P03_c02.jpg scan_box=859,688,1090,788 size=700x303 on=G02
2026-12-03 16:00:03 UTC  CROP  P04 P04_c01.jpg scan_box=487,827,768,943 size=700x289
2026-12-03 16:00:03 UTC  CROP  P04 P04_c02.jpg scan_box=838,836,1096,979 size=700x388
2026-12-03 16:00:04 UTC  CROP  P05 P05_c01.jpg scan_box=1052,1007,1183,1098 size=700x486
2026-12-03 16:00:04 UTC  CROP  P06 P06_c01.jpg scan_box=236,1253,939,1386 size=700x132 on=G03
2026-12-03 16:00:04 UTC  CROP  P06 P06_c02.jpg scan_box=916,1264,1307,1490 size=700x405 on=G03
2026-12-03 16:00:04 UTC  CROP  P06 P06_c03.jpg scan_box=1350,1270,1676,1514 size=700x524 on=G03
2026-12-03 16:00:04 UTC  CROP  P07 P07_c01.jpg scan_box=933,1584,1296,1684 size=700x193
2026-12-03 16:00:05 UTC  CROP  P08 P08_c01.jpg scan_box=292,1712,780,1823 size=700x159
2026-12-03 16:00:05 UTC  CROP  P09 P09_c01.jpg scan_box=670,1846,1160,1955 size=700x156
2026-12-03 16:00:05 UTC  CROP  P10 P10_c01.jpg scan_box=1253,1966,1662,2142 size=700x301
2026-12-03 16:02:27 UTC  READINGS  places=11 letters=22 seen_sha256=d39d5823ef21f4c0f598a34ec4fa0ad509f62b6afc56f575946a7d4e7e6d09c8
2026-12-03 16:04:19 UTC  CROP  P06 P06_c04.jpg scan_box=1003,1262,1206,1373 size=700x383 on=G03
2026-12-03 16:04:20 UTC  CROP  P09 P09_c02.jpg scan_box=1192,1850,1314,1983 size=642x700
2026-12-03 16:06:21 UTC  APPLY  places=11 changed=8 page_sha256=2003c34498b31a8b78ee5dbabb4fbd0605ebb461333100ec1fc941a1cbab2854 answers_sha256=9c9316719242eabee1ebff865ab4ae719176496a675f5bcf93bbad77a4616b93 unknown_commands=0
2026-12-03 16:06:21 UTC  DONE  all conditions hold
2026-12-03 16:12:41 UTC  DONE  all conditions hold
```
