# How the run worked: Q57_38_57_284

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_38_57_284

Page: cote 57, scan 284. Written by tools/done.py from out/progress.log, 2026-12-03 20:48:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 3 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:42:49 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=20
2026-12-03 20:42:59 UTC  CROP  P01 P01_c01.jpg scan_box=875,175,1041,243 size=700x287
2026-12-03 20:42:59 UTC  CROP  P02 P02_c01.jpg scan_box=713,337,879,418 size=700x342
2026-12-03 20:42:59 UTC  CROP  P03 P03_c01.jpg scan_box=1230,352,1483,419 size=700x185
2026-12-03 20:42:59 UTC  CROP  P04 P04_c01.jpg scan_box=1407,527,1569,631 size=700x449
2026-12-03 20:42:59 UTC  CROP  P05 P05_c01.jpg scan_box=525,708,1000,791 size=700x122
2026-12-03 20:42:59 UTC  CROP  P06 P06_c01.jpg scan_box=882,758,1029,818 size=700x286
2026-12-03 20:42:59 UTC  CROP  P08 P08_c01.jpg scan_box=500,1027,681,1108 size=700x313
2026-12-03 20:42:59 UTC  CROP  P09 P09_c01.jpg scan_box=676,971,1015,1083 size=700x231
2026-12-03 20:42:59 UTC  CROP  P11 P11_c01.jpg scan_box=942,1306,1283,1457 size=700x310
2026-12-03 20:42:59 UTC  CROP  P12 P12_c01.jpg scan_box=619,1393,946,1557 size=700x351
2026-12-03 20:43:00 UTC  CROP  P12 P12_c02.jpg scan_box=942,1397,1275,1516 size=700x250
2026-12-03 20:43:00 UTC  CROP  P12 P12_c03.jpg scan_box=1271,1379,1542,1514 size=700x349
2026-12-03 20:43:09 UTC  CROP  P13 P13_c01.jpg scan_box=269,1583,400,1695 size=700x598
2026-12-03 20:43:09 UTC  CROP  P15 P15_c01.jpg scan_box=515,1564,656,1674 size=700x546
2026-12-03 20:43:09 UTC  CROP  P16 P16_c01.jpg scan_box=532,1702,773,1828 size=700x366
2026-12-03 20:43:09 UTC  CROP  P18 P18_c01.jpg scan_box=977,1727,1260,1828 size=700x250
2026-12-03 20:43:09 UTC  CROP  P19 P19_c01.jpg scan_box=305,1895,1617,2063 size=700x90
2026-12-03 20:43:09 UTC  CROP  P20 P20_c01.jpg scan_box=610,2054,963,2146 size=700x182
2026-12-03 20:43:09 UTC  CROP  P20 P20_c02.jpg scan_box=907,2023,1212,2130 size=700x246
2026-12-03 20:43:09 UTC  CROP  P21 P21_c01.jpg scan_box=17,1279,142,2028 size=117x700 on=G03
2026-12-03 20:43:09 UTC  CROP  P22 P22_c01.jpg scan_box=100,1108,296,1624 size=266x700 on=G03
2026-12-03 20:43:09 UTC  CROP  P22 P22_c02.jpg scan_box=103,1552,298,2084 size=257x700 on=G03
2026-12-03 20:43:26 UTC  CROP-REFUSED  P19 used=22 cap=22
2026-12-03 20:43:26 UTC  CROP-REFUSED  P21 used=22 cap=22
2026-12-03 20:43:26 UTC  CROP-REFUSED  P22 used=22 cap=22
2026-12-03 20:44:02 UTC  READINGS  places=18 letters=36 seen_sha256=ea764a8bb697d440f1a61b988b57e2d3ea6131fe1282fe23890afb881d7a00a6
2026-12-03 20:44:38 UTC  APPLY-STOPPED  rows P16 and P22 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:44:43 UTC  APPLY-STOPPED  rows P16 and P22 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:45:04 UTC  APPLY  places=18 changed=1 page_sha256=fc922c04809f5ff3434fa78570b44f5004025eb3f34c28202aaf52c3c47a2e45 answers_sha256=0eeb248746f6d6f99e72c4a9f1c39df828883eb76e887b4846214b29c90832c3 unknown_commands=0
2026-12-03 20:45:04 UTC  DONE  all conditions hold
2026-12-03 20:48:10 UTC  DONE  all conditions hold
```
