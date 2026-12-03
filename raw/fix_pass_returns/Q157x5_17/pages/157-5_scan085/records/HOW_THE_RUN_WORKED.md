# How the run worked: Q157x5_17_157-5_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_17_157-5_085

Page: cote 157-5, scan 85. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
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
2026-12-03 15:38:31 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=27
2026-12-03 15:39:42 UTC  CROP  P04 P04_c01.jpg scan_box=1291,526,1638,647 size=700x244
2026-12-03 15:39:42 UTC  CROP  P06 P06_c01.jpg scan_box=1441,585,1628,704 size=700x445
2026-12-03 15:39:42 UTC  CROP  P07 P07_c01.jpg scan_box=382,801,628,902 size=700x287
2026-12-03 15:39:43 UTC  CROP  P08 P08_c01.jpg scan_box=989,735,1499,876 size=700x194
2026-12-03 15:39:43 UTC  CROP  P09 P09_c01.jpg scan_box=747,867,889,959 size=700x454
2026-12-03 15:39:43 UTC  CROP  P11 P11_c01.jpg scan_box=1280,936,1495,1038 size=700x332
2026-12-03 15:39:43 UTC  CROP  P12 P12_c01.jpg scan_box=631,1042,798,1137 size=700x398
2026-12-03 15:39:44 UTC  CROP  P14 P14_c01.jpg scan_box=366,1284,555,1406 size=700x452
2026-12-03 15:39:44 UTC  CROP  P18 P18_c01.jpg scan_box=258,1508,357,1608 size=693x700
2026-12-03 15:39:44 UTC  CROP  P25 P25_c01.jpg scan_box=1247,1792,1609,1943 size=700x292
2026-12-03 15:39:45 UTC  CROP  P26 P26_c01.jpg scan_box=381,2047,624,2161 size=700x328
2026-12-03 15:39:45 UTC  CROP  P28 P28_c01.jpg scan_box=36,575,341,929 size=603x700 on=G02
2026-12-03 15:41:47 UTC  CROP  P04 P04_c02.jpg scan_box=1314,575,1460,694 size=700x571
2026-12-03 15:41:48 UTC  CROP  P06 P06_c02.jpg scan_box=1199,599,1612,717 size=700x200
2026-12-03 15:42:34 UTC  READINGS  places=12 letters=12 seen_sha256=a52bbad70fed86eb586d44fe6363d5f3b117369db793c6fe7050f78f0f7448b9
2026-12-03 15:44:10 UTC  CROP  X01 X01_c01.jpg scan_box=683,1464,1143,1618 size=700x234 on=G03
2026-12-03 15:44:10 UTC  CROP  X02 X02_c01.jpg scan_box=912,1505,1349,1661 size=700x250 on=G03
2026-12-03 15:45:55 UTC  APPLY  places=12 changed=9 page_sha256=f3493af344a72a815dd4c525480cdd992379bd63f8afe5c4ecaa6e45f48883c8 answers_sha256=6bdf1c80f1ed5368091b38e136e6d11ef3b9cc448935858a3c85f660e66d4a7c unknown_commands=0
2026-12-03 15:45:55 UTC  DONE  all conditions hold
2026-12-03 16:08:16 UTC  DONE  all conditions hold
```
