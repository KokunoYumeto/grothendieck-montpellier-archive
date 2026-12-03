# How the run worked: Q57_25_57_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_25_57_134

Page: cote 57, scan 134. Written by tools/done.py from out/progress.log, 2026-12-03 15:08:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 15.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:01:44 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=48
2026-12-03 15:02:39 UTC  CROP  P02 P02_c01.jpg scan_box=1412,239,1507,294 size=700x405
2026-12-03 15:02:39 UTC  CROP  P05 P05_c01.jpg scan_box=608,530,1082,601 size=700x105
2026-12-03 15:02:40 UTC  CROP  P06 P06_c01.jpg scan_box=604,594,1221,686 size=700x104
2026-12-03 15:02:40 UTC  CROP  P17 P17_c01.jpg scan_box=787,961,889,1007 size=700x316
2026-12-03 15:02:40 UTC  CROP  P26 P26_c01.jpg scan_box=364,1193,444,1258 size=700x569
2026-12-03 15:02:40 UTC  CROP  P30 P30_c01.jpg scan_box=1594,1330,1724,1424 size=700x506 on=page.jpg
2026-12-03 15:02:41 UTC  CROP  P32 P32_c01.jpg scan_box=1598,1389,1724,1479 size=700x500 on=page.jpg
2026-12-03 15:02:41 UTC  CROP  P38 P38_c01.jpg scan_box=1574,1499,1724,1566 size=700x313 on=page.jpg
2026-12-03 15:02:41 UTC  CROP  P40 P40_c01.jpg scan_box=1531,1597,1724,1687 size=700x326 on=page.jpg
2026-12-03 15:02:41 UTC  CROP  P41 P41_c01.jpg scan_box=774,1885,992,1951 size=700x212
2026-12-03 15:02:41 UTC  CROP  P46 P46_c01.jpg scan_box=632,2054,843,2111 size=700x189
2026-12-03 15:02:42 UTC  CROP  P49 P49_c01.jpg scan_box=31,1326,287,1648 size=557x700 on=page.jpg
2026-12-03 15:03:49 UTC  CROP  P05 P05_c02.jpg scan_box=661,537,734,590 size=700x508
2026-12-03 15:03:49 UTC  CROP  P06 P06_c02.jpg scan_box=663,598,734,653 size=700x542
2026-12-03 15:03:50 UTC  CROP  P13 P13_c01.jpg scan_box=1555,798,1709,866 size=700x309
2026-12-03 15:04:37 UTC  READINGS  places=13 letters=14 seen_sha256=85a48c18cbde20944343df801ffd1710fa45505861c9387a65cd40bf05dff14c
2026-12-03 15:06:46 UTC  CROP  X01 X01_c01.jpg scan_box=974,762,1252,814 size=700x131 on=G03
2026-12-03 15:06:46 UTC  CROP  X02 X02_c01.jpg scan_box=1146,1458,1302,1506 size=700x215 on=G05
2026-12-03 15:06:46 UTC  CROP  P24 P24_c01.jpg scan_box=269,1096,345,1161 size=700x599
2026-12-03 15:06:47 UTC  CROP  P28 P28_c01.jpg scan_box=838,1253,1008,1306 size=700x218
2026-12-03 15:08:14 UTC  APPLY  places=13 changed=13 page_sha256=b2b8409d643a343e178764fbbe0f9ebcd08c3107792fe03f13ada41be1e417ac answers_sha256=81aa9723a11b5c6fabb0e6d2a8059dfafb4562cd9d3079e108c1ada36c6b627d unknown_commands=0
2026-12-03 15:08:14 UTC  DONE  all conditions hold
```
