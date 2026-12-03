# How the run worked: Q157x3_52_157-3_258

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_52_157-3_258

Page: cote 157-3, scan 258. Written by tools/done.py from out/progress.log, 2026-12-03 18:29:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:14:26 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=19
2026-12-03 18:15:16 UTC  CROP  P01 P01_c01.jpg scan_box=1204,77,1546,173 size=700x196
2026-12-03 18:15:16 UTC  CROP  P05 P05_c01.jpg scan_box=1420,276,1599,373 size=700x379
2026-12-03 18:15:16 UTC  CROP  P07 P07_c01.jpg scan_box=790,524,927,618 size=700x480
2026-12-03 18:15:16 UTC  CROP  P09 P09_c01.jpg scan_box=487,664,604,768 size=700x622
2026-12-03 18:15:16 UTC  CROP  P14 P14_c01.jpg scan_box=254,1270,413,1430 size=696x700
2026-12-03 18:15:17 UTC  CROP  P15 P15_c01.jpg scan_box=251,1563,416,1668 size=700x445
2026-12-03 18:15:17 UTC  CROP  P18 P18_c01.jpg scan_box=518,1848,629,1981 size=584x700
2026-12-03 18:15:17 UTC  CROP  P18 P18_c02.jpg scan_box=928,1785,1056,1916 size=684x700
2026-12-03 18:15:17 UTC  CROP  P19 P19_c01.jpg scan_box=898,2133,1091,2249 size=700x421 on=G04
2026-12-03 18:15:17 UTC  CROP  P20 P20_c01.jpg scan_box=21,549,480,1256 size=454x700 on=G02
2026-12-03 18:16:22 UTC  CROP  P20 P20_c02.jpg scan_box=28,963,369,1303 size=700x698 on=page.jpg
2026-12-03 18:16:59 UTC  READINGS  places=8 letters=8 seen_sha256=1451d1caffa174c7969d3c75250325d4b491191c81fc4667b5031fa5047191a2
2026-12-03 18:18:40 UTC  APPLY  places=8 changed=5 page_sha256=9015c58192a79096436ae216124f04d6bc493440057724ad1a6dad85dbaacc9d answers_sha256=cd0483be37a03fabb2b03c9ac65b4acd37882cc091bb66545bfd8624bc779774 unknown_commands=0
2026-12-03 18:18:40 UTC  DONE  all conditions hold
2026-12-03 18:29:20 UTC  DONE  all conditions hold
```
