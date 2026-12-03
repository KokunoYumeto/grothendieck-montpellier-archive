# How the run worked: Q157x2_24_157-2_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_24_157-2_121

Page: cote 157-2, scan 121. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:34 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=18
2026-12-03 16:02:53 UTC  CROP  P01 P01_c01.jpg scan_box=417,181,745,271 size=700x192 on=G01
2026-12-03 16:02:53 UTC  CROP  P05 P05_c01.jpg scan_box=1332,594,1639,709 size=700x262 on=G02
2026-12-03 16:02:54 UTC  CROP  P07 P07_c01.jpg scan_box=824,1058,939,1150 size=700x560 on=G03
2026-12-03 16:02:54 UTC  CROP  P09 P09_c01.jpg scan_box=677,1255,952,1343 size=700x224 on=G03
2026-12-03 16:02:54 UTC  CROP  P10 P10_c01.jpg scan_box=300,1409,538,1511 size=700x300 on=G03
2026-12-03 16:02:54 UTC  CROP  P13 P13_c01.jpg scan_box=311,1673,652,1791 size=700x242 on=G04
2026-12-03 16:02:54 UTC  CROP  P14 P14_c01.jpg scan_box=894,1588,1006,1668 size=700x500 on=G04
2026-12-03 16:02:55 UTC  CROP  P15 P15_c01.jpg scan_box=1356,1532,1632,1612 size=700x203 on=G04
2026-12-03 16:02:55 UTC  CROP  P17 P17_c01.jpg scan_box=1016,1792,1583,1907 size=700x142 on=G04
2026-12-03 16:02:55 UTC  CROP  P17 P17_c02.jpg scan_box=1117,1901,1647,2044 size=700x189 on=G04
2026-12-03 16:02:55 UTC  CROP  P18 P18_c01.jpg scan_box=479,2136,958,2249 size=700x165 on=G04
2026-12-03 16:02:56 UTC  CROP  P18 P18_c02.jpg scan_box=858,2202,1224,2336 size=700x256 on=G04
2026-12-03 16:02:56 UTC  CROP  P19 P19_c01.jpg scan_box=16,1248,583,1780 size=700x657 on=G03
2026-12-03 16:02:56 UTC  CROP  P19 P19_c02.jpg scan_box=14,1618,445,2183 size=534x700 on=G03
2026-12-03 16:04:57 UTC  READINGS  places=11 letters=11 seen_sha256=881cba47155f61331f52e5487b8c02492568eb586261ce2c5bbd12b3d5953f60
2026-12-03 16:06:21 UTC  CROP  P05 P05_c02.jpg scan_box=1440,616,1503,685 size=639x700 on=G02
2026-12-03 16:08:07 UTC  APPLY  places=11 changed=9 page_sha256=7a4243c209ae4b4d0f9ff1b34cc1d95b9c3decb00ae225e8e28c058eea75d65b answers_sha256=67a5fd7cfcbe5e50773ce9df48093f97fc64502659511266538f4cf33296f4a3 unknown_commands=0
2026-12-03 16:08:08 UTC  DONE  all conditions hold
2026-12-03 16:25:13 UTC  DONE  all conditions hold
```
