# How the run worked: Q157x1_45_157-1_229

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_45_157-1_229

Page: cote 157-1, scan 229. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:25 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=20
2026-12-03 15:40:13 UTC  CROP  P01 P01_c01.jpg scan_box=772,31,1187,129 size=700x165
2026-12-03 15:40:13 UTC  CROP  P02 P02_c01.jpg scan_box=1211,40,1420,135 size=700x318
2026-12-03 15:40:13 UTC  CROP  P04 P04_c01.jpg scan_box=649,561,772,635 size=700x421
2026-12-03 15:40:14 UTC  CROP  P05 P05_c01.jpg scan_box=1391,552,1534,644 size=700x450
2026-12-03 15:40:14 UTC  CROP  P07 P07_c01.jpg scan_box=226,838,564,940 size=700x211
2026-12-03 15:40:14 UTC  CROP  P08 P08_c01.jpg scan_box=1286,906,1410,989 size=700x469
2026-12-03 15:40:14 UTC  CROP  P11 P11_c01.jpg scan_box=1342,1215,1479,1291 size=700x388
2026-12-03 15:40:15 UTC  CROP  P12 P12_c01.jpg scan_box=789,1377,986,1465 size=700x313
2026-12-03 15:40:15 UTC  CROP  P13 P13_c01.jpg scan_box=1414,1311,1623,1441 size=700x435
2026-12-03 15:40:15 UTC  CROP  P17 P17_c01.jpg scan_box=588,1835,792,1922 size=700x299
2026-12-03 15:40:15 UTC  CROP  P18 P18_c01.jpg scan_box=287,1957,395,2037 size=700x519
2026-12-03 15:40:16 UTC  CROP  P18 P18_c02.jpg scan_box=649,1923,821,2031 size=700x440
2026-12-03 15:40:16 UTC  CROP  P18 P18_c03.jpg scan_box=1000,1885,1418,1985 size=700x167
2026-12-03 15:40:16 UTC  CROP  P19 P19_c01.jpg scan_box=249,2114,488,2208 size=700x275
2026-12-03 15:40:16 UTC  CROP  P19 P19_c02.jpg scan_box=221,2186,526,2288 size=700x234
2026-12-03 15:40:17 UTC  CROP  P19 P19_c03.jpg scan_box=236,2269,503,2349 size=700x210
2026-12-03 15:40:18 UTC  CROP  P20 P20_c01.jpg scan_box=927,2217,1066,2305 size=700x443
2026-12-03 15:41:59 UTC  READINGS  places=13 letters=13 seen_sha256=fdc0338588346165188f717a7b49d948da007b3ecd8fb5ad5228d845727d5606
2026-12-03 15:43:46 UTC  CROP  P02 P02_c02.jpg scan_box=1118,287,1569,399 size=700x174 on=page.jpg
2026-12-03 15:43:46 UTC  CROP  X01 X01_c01.jpg scan_box=462,1430,541,1490 size=700x532 on=G04
2026-12-03 15:44:55 UTC  APPLY  places=13 changed=13 page_sha256=7dba35fb6e3eb42ed9d5de9434016bbe3ebb98b4b23363108239b482a10612ec answers_sha256=b5893ead36017b1777f73210565f20917b2df8ce949f5269b14801597e11406b unknown_commands=0
2026-12-03 15:44:55 UTC  DONE  all conditions hold
2026-12-03 16:04:12 UTC  DONE  all conditions hold
```
