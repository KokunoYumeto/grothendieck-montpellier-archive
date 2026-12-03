# How the run worked: Q157x1_10_157-1_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_10_157-1_048

Page: cote 157-1, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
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
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:06 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=13
2026-12-03 16:00:19 UTC  CROP  P01 P01_c01.jpg scan_box=1000,50,1155,134 size=700x379
2026-12-03 16:00:20 UTC  CROP  P02 P02_c01.jpg scan_box=323,151,593,226 size=700x194
2026-12-03 16:00:20 UTC  CROP  P07 P07_c01.jpg scan_box=882,1162,1309,1291 size=700x211
2026-12-03 16:00:20 UTC  CROP  P08 P08_c01.jpg scan_box=816,1291,1441,1517 size=700x253
2026-12-03 16:00:20 UTC  CROP  P09 P09_c01.jpg scan_box=1036,1567,1604,1724 size=700x193
2026-12-03 16:00:21 UTC  CROP  P10 P10_c01.jpg scan_box=233,1728,421,1792 size=700x238
2026-12-03 16:00:21 UTC  CROP  P13 P13_c01.jpg scan_box=1214,1973,1402,2077 size=700x387
2026-12-03 16:00:21 UTC  CROP  P15 P15_c01.jpg scan_box=19,1655,335,2195 size=410x700 on=G05
2026-12-03 16:02:17 UTC  CROP  P09 P09_c02.jpg scan_box=1415,1642,1579,1718 size=700x324
2026-12-03 16:02:17 UTC  CROP  P15 P15_c02.jpg scan_box=65,1583,456,1910 size=700x585 on=G04
2026-12-03 16:03:43 UTC  READINGS  places=8 letters=8 seen_sha256=b4bb602987f8cbaed178d48ae3a8e5641ebe5725c8bb078d73f351885f09b6b6
2026-12-03 16:05:41 UTC  CROP  P03 P03_c01.jpg scan_box=881,344,1028,460 size=700x552 on=G01
2026-12-03 16:08:12 UTC  APPLY  places=8 changed=6 page_sha256=e50d545958b1b1e8392ee147a12978e1b01b030583a434b18b719e71fdb386ec answers_sha256=6d34c0d11d7180cb7cc828995916fe8161f536a0c12030ed551e0717613b7283 unknown_commands=0
2026-12-03 16:08:12 UTC  DONE  all conditions hold
2026-12-03 16:31:33 UTC  DONE  all conditions hold
```
