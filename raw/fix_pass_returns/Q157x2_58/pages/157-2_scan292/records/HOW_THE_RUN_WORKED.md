# How the run worked: Q157x2_58_157-2_292

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_58_157-2_292

Page: cote 157-2, scan 292. Written by tools/done.py from out/progress.log, 2026-12-03 17:43:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:19:35 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=28
2026-12-03 17:21:32 UTC  CROP  P01 P01_c01.jpg scan_box=654,193,1041,286 size=700x168
2026-12-03 17:21:33 UTC  CROP  P01 P01_c02.jpg scan_box=1390,200,1627,286 size=700x254
2026-12-03 17:21:33 UTC  CROP  P03 P03_c01.jpg scan_box=238,386,593,452 size=700x130
2026-12-03 17:21:33 UTC  CROP  P04 P04_c01.jpg scan_box=1164,358,1301,416 size=700x296
2026-12-03 17:21:33 UTC  CROP  P05 P05_c01.jpg scan_box=286,465,500,534 size=700x226
2026-12-03 17:21:33 UTC  CROP  P08 P08_c01.jpg scan_box=266,623,466,708 size=700x298
2026-12-03 17:21:33 UTC  CROP  P13 P13_c01.jpg scan_box=1169,758,1264,839 size=700x597
2026-12-03 17:21:34 UTC  CROP  P14 P14_c01.jpg scan_box=939,978,1191,1057 size=700x219
2026-12-03 17:21:34 UTC  CROP  P15 P15_c01.jpg scan_box=1370,933,1643,1022 size=700x228
2026-12-03 17:21:34 UTC  CROP  P16 P16_c01.jpg scan_box=601,1087,719,1182 size=700x564
2026-12-03 17:21:34 UTC  CROP  P19 P19_c01.jpg scan_box=751,1279,906,1372 size=700x420
2026-12-03 17:21:34 UTC  CROP  P22 P22_c01.jpg scan_box=753,1860,1003,1938 size=700x218
2026-12-03 17:21:34 UTC  CROP  P29 P29_c01.jpg scan_box=241,295,649,661 size=700x628 on=G01
2026-12-03 17:21:35 UTC  CROP  P29 P29_c02.jpg scan_box=0,510,474,1106 size=557x700 on=G02
2026-12-03 17:23:44 UTC  READINGS  places=12 letters=12 seen_sha256=f8e69fe6729cd0a7523c5beb3e52bfc8325fd298f7c7f940ee04369c8a1c090e
2026-12-03 17:27:56 UTC  CROP  X01 X01_c01.jpg scan_box=922,1942,1071,2015 size=700x343 on=G05
2026-12-03 17:33:09 UTC  APPLY  places=12 changed=9 page_sha256=eb2884bd83ae15fed738bb2937d53d6523e9dfe5e56f4a90b6de73104c83a12d answers_sha256=4f35dcbde3217f792db91bf411fe4664ebf20f310419efc137c7c77aabf099e2 unknown_commands=0
2026-12-03 17:33:09 UTC  DONE  all conditions hold
2026-12-03 17:43:13 UTC  DONE  all conditions hold
```
