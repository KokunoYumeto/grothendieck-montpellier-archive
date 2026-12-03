# How the run worked: Q157x5a_15_157-5_600

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_15_157-5_600

Page: cote 157-5, scan 600. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:15 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=36
2026-12-03 15:15:54 UTC  CROP  P01 P01_c01.jpg scan_box=1251,109,1326,220 size=473x700
2026-12-03 15:15:55 UTC  CROP  P03 P03_c01.jpg scan_box=1364,199,1574,281 size=700x273
2026-12-03 15:15:55 UTC  CROP  P07 P07_c01.jpg scan_box=275,513,509,603 size=700x269
2026-12-03 15:15:55 UTC  CROP  P10 P10_c01.jpg scan_box=263,735,729,858 size=700x185
2026-12-03 15:15:55 UTC  CROP  P17 P17_c01.jpg scan_box=1447,1103,1658,1229 size=700x418
2026-12-03 15:15:56 UTC  CROP  P19 P19_c01.jpg scan_box=705,1372,995,1469 size=700x234
2026-12-03 15:15:56 UTC  CROP  P21 P21_c01.jpg scan_box=729,1436,856,1549 size=700x623
2026-12-03 15:15:56 UTC  CROP  P22 P22_c01.jpg scan_box=1001,1388,1499,1506 size=700x166
2026-12-03 15:15:56 UTC  CROP  P23 P23_c01.jpg scan_box=1147,1386,1671,1546 size=700x214
2026-12-03 15:15:57 UTC  CROP  P24 P24_c01.jpg scan_box=419,1522,817,1681 size=700x280
2026-12-03 15:15:57 UTC  CROP  P27 P27_c01.jpg scan_box=1187,1540,1434,1624 size=700x238
2026-12-03 15:15:57 UTC  CROP  P29 P29_c01.jpg scan_box=1340,1636,1587,1776 size=700x397
2026-12-03 15:15:57 UTC  CROP  P30 P30_c01.jpg scan_box=914,1748,1548,1850 size=700x113
2026-12-03 15:15:58 UTC  CROP  P34 P34_c01.jpg scan_box=1040,1958,1361,2061 size=700x225
2026-12-03 15:15:58 UTC  CROP  P36 P36_c01.jpg scan_box=1026,2238,1310,2332 size=700x232
2026-12-03 15:15:58 UTC  CROP  P37 P37_c01.jpg scan_box=20,1554,273,1883 size=538x700
2026-12-03 15:15:58 UTC  CROP  P37 P37_c02.jpg scan_box=7,1846,234,2127 size=565x700
2026-12-03 15:16:52 UTC  CROP  P03 P03_c02.jpg scan_box=1391,251,1667,321 size=700x178
2026-12-03 15:17:28 UTC  READINGS  places=16 letters=16 seen_sha256=ab0f58458c59bd24461a4b06888fa908acdffe60f06fa8ab4d9c88ddfad181e0
2026-12-03 15:19:28 UTC  CROP  X01 X01_c01.jpg scan_box=913,424,1103,483 size=700x217 on=G01
2026-12-03 15:19:28 UTC  CROP  X02 X02_c01.jpg scan_box=455,575,637,647 size=700x277 on=G01
2026-12-03 15:19:28 UTC  CROP  X03 X03_c01.jpg scan_box=473,1714,749,1827 size=700x287 on=G03
2026-12-03 15:20:57 UTC  APPLY  places=16 changed=16 page_sha256=9dc8637fd47dd89fe140e1af399c9c22dba868582b4cf580f62b15d238a6fdb6 answers_sha256=5d856cf615dfc099afb2aaa58a4514b4d5e266bc8ea8055d1cec539d70ee131f unknown_commands=0
2026-12-03 15:20:57 UTC  DONE  all conditions hold
2026-12-03 15:51:00 UTC  APPLY  places=16 changed=16 page_sha256=975485ee54fabbcaef1453d479614150e4ac410bf5a3960775b9ec5e708324c9 answers_sha256=74c690d013882cbfbe8f2d913c659903a3a961a4701c8d3c5db1af0014c96ad8 unknown_commands=0
2026-12-03 15:51:00 UTC  DONE  all conditions hold
2026-12-03 15:58:47 UTC  DONE  all conditions hold
```
