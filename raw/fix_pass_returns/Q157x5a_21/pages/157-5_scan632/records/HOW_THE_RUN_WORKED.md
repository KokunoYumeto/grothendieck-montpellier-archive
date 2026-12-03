# How the run worked: Q157x5a_21_157-5_632

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_21_157-5_632

Page: cote 157-5, scan 632. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:35 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=18
2026-12-03 15:40:46 UTC  CROP  P02 P02_c01.jpg scan_box=449,163,771,231 size=700x148
2026-12-03 15:40:46 UTC  CROP  P04 P04_c01.jpg scan_box=434,306,903,515 size=700x312
2026-12-03 15:40:46 UTC  CROP  P04 P04_c02.jpg scan_box=453,516,1058,606 size=700x104
2026-12-03 15:40:47 UTC  CROP  P04 P04_c03.jpg scan_box=466,604,1108,695 size=700x99
2026-12-03 15:40:47 UTC  CROP  P09 P09_c01.jpg scan_box=474,1256,692,1353 size=700x311
2026-12-03 15:40:48 UTC  CROP  P09 P09_c02.jpg scan_box=274,1270,468,1369 size=700x357
2026-12-03 15:40:48 UTC  CROP  P10 P10_c01.jpg scan_box=546,1445,687,1543 size=700x487
2026-12-03 15:40:48 UTC  CROP  P11 P11_c01.jpg scan_box=479,1556,629,1656 size=700x467
2026-12-03 15:40:48 UTC  CROP  P13 P13_c01.jpg scan_box=752,1662,830,1738 size=700x682
2026-12-03 15:40:49 UTC  CROP  P14 P14_c01.jpg scan_box=1183,1777,1280,1857 size=700x577
2026-12-03 15:40:49 UTC  CROP  P15 P15_c01.jpg scan_box=678,1927,792,1988 size=700x375 on=G05
2026-12-03 15:40:49 UTC  CROP  P16 P16_c01.jpg scan_box=506,1988,927,2083 size=700x158 on=G05
2026-12-03 15:40:50 UTC  CROP  P18 P18_c01.jpg scan_box=1160,2204,1374,2285 size=700x265
2026-12-03 15:42:17 UTC  READINGS  places=10 letters=10 seen_sha256=75c94ccc0410347613a8a4dabe8c86406eb8fee7320d1cffacba786a199f935a
2026-12-03 15:42:44 UTC  CROP  P04 P04_c04.jpg scan_box=603,437,692,502 size=700x511
2026-12-03 15:44:46 UTC  APPLY  places=10 changed=9 page_sha256=bc881a3169165198308fc02e9e227284558ad3e0b266fb3ddbf47f211549014e answers_sha256=b5b5139da1f9d6bea8ae13319c521d34e8f4a1c71e10fa01e52ce19b77c4a294 unknown_commands=0
2026-12-03 15:44:46 UTC  DONE  all conditions hold
```
