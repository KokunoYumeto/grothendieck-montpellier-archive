# How the run worked: WT34A_34_112

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run WT34A_34_112

Page: cote 34, scan 112. Written by tools/done.py from out/progress.log, 2026-12-01 14:38:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:09:51 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=7
2026-12-01 14:10:35 UTC  CROP  P01 P01_c01.jpg scan_box=282,47,580,178 size=700x308
2026-12-01 14:10:35 UTC  CROP  P01 P01_c02.jpg scan_box=290,180,1022,258 size=700x75
2026-12-01 14:10:36 UTC  CROP  P04 P04_c01.jpg scan_box=1065,261,1153,322 size=700x485
2026-12-01 14:10:36 UTC  CROP  P07 P07_c01.jpg scan_box=570,693,800,795 size=700x310
2026-12-01 14:10:36 UTC  CROP  P09 P09_c01.jpg scan_box=1322,975,1550,1035 size=700x184
2026-12-01 14:10:36 UTC  CROP  P10 P10_c01.jpg scan_box=1513,1070,1598,1123 size=700x436
2026-12-01 14:10:36 UTC  CROP  P14 P14_c01.jpg scan_box=969,1231,1200,1300 size=700x209
2026-12-01 14:10:37 UTC  CROP  P14 P14_c02.jpg scan_box=1253,1237,1466,1312 size=700x246
2026-12-01 14:10:37 UTC  CROP  P16 P16_c01.jpg scan_box=471,1423,547,1491 size=700x626
2026-12-01 14:10:51 UTC  CROP  P01 P01_c03.jpg scan_box=298,183,580,260 size=700x191
2026-12-01 14:10:51 UTC  CROP  P01 P01_c04.jpg scan_box=553,176,1023,257 size=700x121
2026-12-01 14:10:52 UTC  CROP  P04 P04_c02.jpg scan_box=1085,270,1148,338 size=649x700
2026-12-01 14:10:52 UTC  CROP  P14 P14_c03.jpg scan_box=295,1139,770,1235 size=700x141
2026-12-01 14:11:11 UTC  READINGS  places=7 letters=10 seen_sha256=c9d41606ab7c59bb1ddf3f8bac59538542840137e38901769ed8039cc86e72fb
2026-12-01 14:11:42 UTC  APPLY  places=7 changed=2 page_sha256=1eb02015e4b7158436c2e75ac12a72d0d2cce234207683379bcb0534a9126859 answers_sha256=470f77f69c2862f6da55bc3a491799ef7ba722ee65295058d5e8aea02bcca182 unknown_commands=0
2026-12-01 14:11:42 UTC  DONE  all conditions hold
2026-12-01 14:36:27 UTC  DONE  all conditions hold
2026-12-01 14:38:39 UTC  READINGS  places=7 letters=10 seen_sha256=249372d3b8c2f379e2cdeee84639a6665162e9e1ae1982776e2d3a2d187878b6
2026-12-01 14:38:39 UTC  APPLY  places=7 changed=2 page_sha256=1eb02015e4b7158436c2e75ac12a72d0d2cce234207683379bcb0534a9126859 answers_sha256=470f77f69c2862f6da55bc3a491799ef7ba722ee65295058d5e8aea02bcca182 unknown_commands=0
2026-12-01 14:38:39 UTC  DONE  all conditions hold
2026-12-01 14:38:42 UTC  DONE  all conditions hold
```
