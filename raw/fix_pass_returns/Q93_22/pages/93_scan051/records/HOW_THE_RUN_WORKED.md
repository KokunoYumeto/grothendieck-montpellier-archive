# How the run worked: Q93_22_93_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_22_93_051

Page: cote 93, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 13:42:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P03 (none (G01 x1.00)).

## The log

```
2026-12-02 13:15:54 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=25
2026-12-02 13:17:39 UTC  CROP  P04 P04_c01.jpg scan_box=860,310,1121,365 size=700x148
2026-12-02 13:17:39 UTC  CROP  P05 P05_c01.jpg scan_box=1192,414,1661,476 size=700x93
2026-12-02 13:17:39 UTC  CROP  P06 P06_c01.jpg scan_box=1231,525,1281,582 size=614x700
2026-12-02 13:17:39 UTC  CROP  P10 P10_c01.jpg scan_box=970,703,1041,762 size=700x582
2026-12-02 13:17:39 UTC  CROP  P12 P12_c01.jpg scan_box=495,742,862,789 size=700x90
2026-12-02 13:17:39 UTC  CROP  P14 P14_c01.jpg scan_box=345,1018,530,1071 size=700x201
2026-12-02 13:17:40 UTC  CROP  P17 P17_c01.jpg scan_box=583,1094,745,1159 size=700x281
2026-12-02 13:17:40 UTC  CROP  P18 P18_c01.jpg scan_box=1087,1082,1356,1166 size=700x219
2026-12-02 13:17:40 UTC  CROP  P20 P20_c01.jpg scan_box=532,1232,817,1284 size=700x128
2026-12-02 13:17:40 UTC  CROP  P25 P25_c01.jpg scan_box=325,1891,716,1957 size=700x118
2026-12-02 13:17:40 UTC  CROP  X01 X01_c01.jpg scan_box=1421,669,1654,725 size=700x168 on=G02
2026-12-02 13:17:40 UTC  CROP  X02 X02_c01.jpg scan_box=250,705,750,746 size=700x57 on=G02
2026-12-02 13:18:53 UTC  READINGS  places=11 letters=20 seen_sha256=5eb583a7ca85faff1618287e75a382044b8c371e4a7fc0a360779fd0f31499c1
2026-12-02 13:20:45 UTC  CROP  P10 P10_c02.jpg scan_box=310,707,499,751 size=700x163
2026-12-02 13:20:45 UTC  CROP  P25 P25_c02.jpg scan_box=1524,1691,1650,1754 size=700x350
2026-12-02 13:23:22 UTC  APPLY  places=11 changed=10 page_sha256=11d04a3bda662303e0f5bef118c4c23e03d4e8257cb31a4cb9de1706b89ed69d answers_sha256=f69467a5b4d7df91cf9ee0978510253f6e6da2dc817190bb45c8c96ffdc08333 unknown_commands=0
2026-12-02 13:23:22 UTC  DONE  all conditions hold
2026-12-02 13:34:16 UTC  APPLY  places=11 changed=10 page_sha256=11d04a3bda662303e0f5bef118c4c23e03d4e8257cb31a4cb9de1706b89ed69d answers_sha256=f69467a5b4d7df91cf9ee0978510253f6e6da2dc817190bb45c8c96ffdc08333 unknown_commands=0
2026-12-02 13:34:16 UTC  DONE  all conditions hold
2026-12-02 13:39:19 UTC  APPLY  places=11 changed=10 page_sha256=11d04a3bda662303e0f5bef118c4c23e03d4e8257cb31a4cb9de1706b89ed69d answers_sha256=1cba5857ea768e68cdd661eb1ce61b2f9ececeb9e4cbbf4d96c5231827fd9761 unknown_commands=0
2026-12-02 13:39:19 UTC  DONE  all conditions hold
2026-12-02 13:42:24 UTC  DONE  all conditions hold
```
