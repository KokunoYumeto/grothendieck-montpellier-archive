# How the run worked: Q25_09_25_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_09_25_038

Page: cote 25, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:15:04 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=27
2026-12-03 20:15:16 UTC  CROP  P01 P01_c01.jpg scan_box=61,57,340,195 size=700x346 on=page.jpg
2026-12-03 20:15:17 UTC  CROP  P04 P04_c01.jpg scan_box=1105,384,1534,443 size=700x96
2026-12-03 20:15:17 UTC  CROP  P17 P17_c01.jpg scan_box=1206,1319,1421,1384 size=700x212
2026-12-03 20:15:17 UTC  CROP  P22 P22_c01.jpg scan_box=814,1524,1107,1614 size=700x215
2026-12-03 20:15:17 UTC  CROP  P27 P27_c01.jpg scan_box=196,1878,625,2016 size=700x225
2026-12-03 20:15:17 UTC  CROP  P27 P27_c02.jpg scan_box=788,1867,1357,1972 size=700x129
2026-12-03 20:15:17 UTC  CROP  P27 P27_c03.jpg scan_box=901,1960,1562,2108 size=700x157
2026-12-03 20:15:17 UTC  CROP  P29 P29_c01.jpg scan_box=1508,0,1680,92 size=700x374 on=page.jpg
2026-12-03 20:15:30 UTC  READINGS  places=6 letters=6 seen_sha256=a388d0e924d239c140bc3cb00dc1fef72f9b0f9cd7350f5623391610413f508d
2026-12-03 20:15:37 UTC  CROP  X01 X01_c01.jpg scan_box=185,99,312,162 size=700x347 on=G01
2026-12-03 20:15:37 UTC  CROP  X02 X02_c01.jpg scan_box=473,1249,1089,1323 size=700x84 on=G04
2026-12-03 20:15:37 UTC  CROP  X03 X03_c01.jpg scan_box=836,373,966,450 size=700x415 on=G02
2026-12-03 20:15:37 UTC  CROP  P25 P25_c01.jpg scan_box=629,1740,867,1829 size=700x262
2026-12-03 20:15:37 UTC  CROP  P15 P15_c01.jpg scan_box=482,1243,894,1325 size=700x139
2026-12-03 20:16:19 UTC  APPLY-STOPPED  rows P27 and P29 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:16:24 UTC  APPLY-STOPPED  rows P27 and P29 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:16:35 UTC  APPLY  places=6 changed=8 page_sha256=15b106385a25d2abb0e5e182a1579da655b4700336f5b3b70e5e5c90b527b19b answers_sha256=37d33549d9c5441c8173f5829982b80278190fd1cd96d2a11590e4ccba32ba70 unknown_commands=0
2026-12-03 20:16:35 UTC  DONE  all conditions hold
2026-12-03 20:18:43 UTC  DONE  all conditions hold
```
