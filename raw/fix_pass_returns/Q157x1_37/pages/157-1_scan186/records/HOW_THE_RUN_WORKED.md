# How the run worked: Q157x1_37_157-1_186

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_37_157-1_186

Page: cote 157-1, scan 186. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:55 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=28
2026-12-03 15:21:41 UTC  CROP  P05 P05_c01.jpg scan_box=1074,141,1363,213 size=700x174
2026-12-03 15:21:41 UTC  CROP  P07 P07_c01.jpg scan_box=887,372,980,468 size=678x700
2026-12-03 15:21:41 UTC  CROP  P07 P07_c02.jpg scan_box=1090,368,1214,463 size=700x536
2026-12-03 15:21:41 UTC  CROP  P09 P09_c01.jpg scan_box=889,470,1070,568 size=700x379
2026-12-03 15:21:42 UTC  CROP  P09 P09_c02.jpg scan_box=1078,467,1217,555 size=700x443
2026-12-03 15:21:42 UTC  CROP  P13 P13_c01.jpg scan_box=557,1008,671,1085 size=700x473
2026-12-03 15:21:43 UTC  CROP  P23 P23_c01.jpg scan_box=217,1959,332,2040 size=700x493
2026-12-03 15:21:43 UTC  CROP  P25 P25_c01.jpg scan_box=846,1984,1124,2067 size=700x209
2026-12-03 15:21:43 UTC  CROP  P26 P26_c01.jpg scan_box=231,2133,363,2235 size=700x541
2026-12-03 15:21:43 UTC  CROP  P27 P27_c01.jpg scan_box=256,2271,542,2348 size=700x188
2026-12-03 15:22:45 UTC  CROP  P07 P07_c03.jpg scan_box=978,396,1089,448 size=700x328
2026-12-03 15:22:46 UTC  CROP  P09 P09_c03.jpg scan_box=1179,467,1388,550 size=700x278
2026-12-03 15:23:38 UTC  READINGS  places=8 letters=8 seen_sha256=41d0b7c89602ec6f33185bb3d7df15fd564eb1a4a540b67a0abb7c0043399e64
2026-12-03 15:25:26 UTC  APPLY  places=8 changed=6 page_sha256=390e3b38ead72bd9c41a47047797680f81cf45e4eb537bfae63f52cbedad645d answers_sha256=db0812904b0897ac94de03d5f1640b1c154905fb1838ee2f5f5393aef0de8d92 unknown_commands=0
2026-12-03 15:25:26 UTC  DONE  all conditions hold
```
