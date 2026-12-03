# How the run worked: Q157x5_87_157-5_437

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_87_157-5_437

Page: cote 157-5, scan 437. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:39 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=17
2026-12-03 15:33:02 UTC  CROP  P01 P01_c01.jpg scan_box=823,99,997,180 size=700x326
2026-12-03 15:33:03 UTC  CROP  P02 P02_c01.jpg scan_box=424,212,517,297 size=700x640
2026-12-03 15:33:03 UTC  CROP  P03 P03_c01.jpg scan_box=1450,167,1584,243 size=700x397
2026-12-03 15:33:03 UTC  CROP  P05 P05_c01.jpg scan_box=721,388,858,460 size=700x368
2026-12-03 15:33:03 UTC  CROP  P06 P06_c01.jpg scan_box=1395,447,1634,505 size=700x170
2026-12-03 15:33:03 UTC  CROP  P07 P07_c01.jpg scan_box=898,498,1383,657 size=700x229
2026-12-03 15:33:04 UTC  CROP  P09 P09_c01.jpg scan_box=929,631,1042,748 size=676x700
2026-12-03 15:33:04 UTC  CROP  P11 P11_c01.jpg scan_box=1438,806,1627,881 size=700x278
2026-12-03 15:33:04 UTC  CROP  P12 P12_c01.jpg scan_box=254,1079,637,1185 size=700x194
2026-12-03 15:33:04 UTC  CROP  P13 P13_c01.jpg scan_box=699,992,987,1094 size=700x248
2026-12-03 15:33:05 UTC  CROP  P16 P16_c01.jpg scan_box=408,1664,606,1800 size=700x481
2026-12-03 15:33:05 UTC  CROP  P18 P18_c01.jpg scan_box=18,14,528,491 size=700x655 on=G01
2026-12-03 15:33:05 UTC  CROP  P18 P18_c02.jpg scan_box=13,286,424,888 size=478x700 on=G02
2026-12-03 15:34:30 UTC  CROP  P07 P07_c02.jpg scan_box=1169,515,1335,593 size=700x329
2026-12-03 15:35:38 UTC  READINGS  places=12 letters=12 seen_sha256=33cc786d8534ab7bd71d3d79f35d5f0e31f0b672307bc19f4935dd229f781ba0
2026-12-03 15:37:41 UTC  APPLY  places=12 changed=9 page_sha256=09c457a58a75328ccc91ba5ec1fd44ca0c3006f3b999e70a67efd7168c1a019e answers_sha256=5f6436a950aa0b5365ffd8cdca5723c4ad3247bcc5f2c6f814f89bf9ca9aba51 unknown_commands=0
2026-12-03 15:37:41 UTC  DONE  all conditions hold
2026-12-03 16:02:26 UTC  DONE  all conditions hold
```
