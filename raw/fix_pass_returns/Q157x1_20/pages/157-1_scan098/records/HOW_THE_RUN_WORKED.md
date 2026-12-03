# How the run worked: Q157x1_20_157-1_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_20_157-1_098

Page: cote 157-1, scan 98. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:40 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=30
2026-12-03 15:51:37 UTC  CROP  P05 P05_c01.jpg scan_box=247,582,378,648 size=700x353
2026-12-03 15:51:38 UTC  CROP  P06 P06_c01.jpg scan_box=376,599,729,726 size=700x252
2026-12-03 15:51:38 UTC  CROP  P07 P07_c01.jpg scan_box=251,741,572,830 size=700x194
2026-12-03 15:51:38 UTC  CROP  P10 P10_c01.jpg scan_box=790,943,1084,1074 size=700x312
2026-12-03 15:51:38 UTC  CROP  P12 P12_c01.jpg scan_box=1176,1012,1416,1104 size=700x268
2026-12-03 15:51:38 UTC  CROP  P14 P14_c01.jpg scan_box=1587,998,1670,1083 size=684x700
2026-12-03 15:51:39 UTC  CROP  P15 P15_c01.jpg scan_box=389,1196,651,1296 size=700x267
2026-12-03 15:51:39 UTC  CROP  P23 P23_c01.jpg scan_box=1350,1582,1677,1696 size=700x244
2026-12-03 15:51:39 UTC  CROP  P25 P25_c01.jpg scan_box=859,1825,960,1901 size=700x527
2026-12-03 15:51:39 UTC  CROP  P28 P28_c01.jpg scan_box=1261,1868,1403,1954 size=700x424
2026-12-03 15:51:40 UTC  CROP  P29 P29_c01.jpg scan_box=521,2039,673,2134 size=700x438
2026-12-03 15:53:24 UTC  READINGS  places=11 letters=11 seen_sha256=62894a7e0e433e7f94604b821d140863db226c414179b5eede0b7255e87d512a
2026-12-03 15:55:39 UTC  APPLY  places=11 changed=7 page_sha256=bf45c8d8c009cadf7550f83b8916230e987569da58f9278c105c35a8d0c4e023 answers_sha256=69bdfe88b98addc3cc6d91e7cb629ec2e7ef6780508aa0671e6d5599af4bee3b unknown_commands=0
2026-12-03 15:55:39 UTC  DONE  all conditions hold
```
