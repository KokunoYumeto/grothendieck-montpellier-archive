# How the run worked: Q157x5_95_157-5_479

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_95_157-5_479

Page: cote 157-5, scan 479. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:27 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=27
2026-12-03 15:59:27 UTC  CROP  P01 P01_c01.jpg scan_box=73,63,366,191 size=700x306
2026-12-03 15:59:27 UTC  CROP  P02 P02_c01.jpg scan_box=604,96,795,193 size=700x355
2026-12-03 15:59:27 UTC  CROP  P03 P03_c01.jpg scan_box=1360,125,1534,188 size=700x253
2026-12-03 15:59:28 UTC  CROP  P05 P05_c01.jpg scan_box=1418,288,1539,358 size=700x405
2026-12-03 15:59:28 UTC  CROP  P06 P06_c01.jpg scan_box=166,363,551,455 size=700x167
2026-12-03 15:59:28 UTC  CROP  P08 P08_c01.jpg scan_box=1195,758,1416,880 size=700x386
2026-12-03 15:59:28 UTC  CROP  P13 P13_c01.jpg scan_box=853,1358,1118,1476 size=700x312
2026-12-03 15:59:29 UTC  CROP  P18 P18_c01.jpg scan_box=779,1650,1199,1761 size=700x185
2026-12-03 15:59:29 UTC  CROP  P20 P20_c01.jpg scan_box=716,1829,1055,1947 size=700x244
2026-12-03 15:59:29 UTC  CROP  P21 P21_c01.jpg scan_box=1296,1815,1671,1926 size=700x207
2026-12-03 15:59:29 UTC  CROP  P22 P22_c01.jpg scan_box=949,1943,1059,2058 size=670x700
2026-12-03 15:59:29 UTC  CROP  P24 P24_c01.jpg scan_box=619,2045,785,2190 size=700x611
2026-12-03 15:59:30 UTC  CROP  P25 P25_c01.jpg scan_box=235,2149,537,2267 size=700x274
2026-12-03 15:59:30 UTC  CROP  P28 P28_c01.jpg scan_box=15,13,364,404 size=625x700 on=G01
2026-12-03 16:01:48 UTC  CROP  P21 P21_c02.jpg scan_box=1427,1840,1668,1961 size=700x351 on=G06
2026-12-03 16:01:48 UTC  CROP  P28 P28_c02.jpg scan_box=185,15,364,120 size=700x411 on=G01
2026-12-03 16:03:11 UTC  READINGS  places=14 letters=14 seen_sha256=d47fcf195dc32369b3c94b5f77d108a111f44f804d179c8b4a8068682eab6794
2026-12-03 16:05:06 UTC  CROP  P21 P21_c03.jpg scan_box=1049,1841,1269,1940 size=700x315 on=G05
2026-12-03 16:05:07 UTC  CROP  X01 X01_c01.jpg scan_box=730,434,968,528 size=700x276 on=G02
2026-12-03 16:07:45 UTC  CROP  X02 X02_c01.jpg scan_box=777,1665,937,1751 size=700x376 on=G05
2026-12-03 16:09:12 UTC  APPLY  places=14 changed=15 page_sha256=bc022eef95dd0a91ab2360da6837ef03ff72cb492125c9e498af856821c0af7a answers_sha256=55e9725072efd03f6daa5587422f4570fbdae6aebf3ca9420a3d05d7f5a1df53 unknown_commands=0
2026-12-03 16:09:12 UTC  DONE  all conditions hold
2026-12-03 16:12:27 UTC  APPLY  places=14 changed=15 page_sha256=bc022eef95dd0a91ab2360da6837ef03ff72cb492125c9e498af856821c0af7a answers_sha256=c8b90aab9f6f4581176c75e02ae5ff1208a01e9ce8388084e5ef828e12789965 unknown_commands=0
2026-12-03 16:12:27 UTC  DONE  all conditions hold
2026-12-03 16:12:48 UTC  DONE  all conditions hold
```
