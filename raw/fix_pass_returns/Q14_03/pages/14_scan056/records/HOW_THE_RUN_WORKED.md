# How the run worked: Q14_03_14_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_03_14_056

Page: cote 14, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 13:39:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:50 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=17
2026-12-02 13:03:09 UTC  CROP  P01 P01_c01.jpg scan_box=670,168,974,261 size=700x214
2026-12-02 13:03:09 UTC  CROP  P02 P02_c01.jpg scan_box=686,272,804,340 size=700x403
2026-12-02 13:03:10 UTC  CROP  P03 P03_c01.jpg scan_box=418,709,609,796 size=700x319
2026-12-02 13:03:10 UTC  CROP  P08 P08_c01.jpg scan_box=459,1211,569,1264 size=700x337
2026-12-02 13:03:10 UTC  CROP  P09 P09_c01.jpg scan_box=525,1221,625,1288 size=700x469
2026-12-02 13:03:11 UTC  CROP  P10 P10_c01.jpg scan_box=1371,1150,1676,1271 size=700x278
2026-12-02 13:03:11 UTC  CROP  P11 P11_c01.jpg scan_box=617,1299,707,1362 size=700x490
2026-12-02 13:03:11 UTC  CROP  P12 P12_c01.jpg scan_box=1156,1301,1239,1363 size=700x523
2026-12-02 13:03:12 UTC  CROP  P11 P11_c02.jpg scan_box=287,1306,377,1397 size=692x700
2026-12-02 13:03:12 UTC  CROP  P12 P12_c02.jpg scan_box=897,1282,984,1384 size=597x700
2026-12-02 13:03:12 UTC  CROP  P13 P13_c01.jpg scan_box=805,1765,930,1834 size=700x386
2026-12-02 13:03:12 UTC  CROP  P13 P13_c02.jpg scan_box=765,1570,919,1629 size=700x268
2026-12-02 13:03:13 UTC  CROP  P14 P14_c01.jpg scan_box=396,1948,453,2020 size=554x700
2026-12-02 13:03:13 UTC  CROP  P15 P15_c01.jpg scan_box=1330,1882,1635,1973 size=700x209
2026-12-02 13:04:02 UTC  READINGS  places=11 letters=22 seen_sha256=1bd8c55a82fd72736ff902dd38a41a9c89c848f8a30c89661e8708c043fc8922
2026-12-02 13:05:26 UTC  CROP  X01 X01_c01.jpg scan_box=426,988,697,1070 size=700x212 on=G03
2026-12-02 13:05:26 UTC  CROP  X02 X02_c01.jpg scan_box=291,2010,409,2085 size=700x445 on=G05
2026-12-02 13:08:34 UTC  APPLY  places=11 changed=5 page_sha256=ff762d230941f29b67a1de3e9e139b3d79bac0d55398c85969cfa3532053aa37 answers_sha256=0e71b43055d845f78e0496f4c145daf04dc1eb0cff9b8617fde55fc28edcd1d3 unknown_commands=0
2026-12-02 13:08:34 UTC  DONE  all conditions hold
2026-12-02 13:37:38 UTC  DONE  all conditions hold
2026-12-02 13:38:30 UTC  APPLY  places=11 changed=5 page_sha256=ff762d230941f29b67a1de3e9e139b3d79bac0d55398c85969cfa3532053aa37 answers_sha256=48cf760f5153fc23d4fe655aabe316c75d75172968b6e88474fec752ea5f9015 unknown_commands=0
2026-12-02 13:38:30 UTC  DONE  all conditions hold
2026-12-02 13:39:15 UTC  DONE  all conditions hold
```
