# How the run worked: Q157x3_14_157-3_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_14_157-3_069

Page: cote 157-3, scan 69. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:56 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=36
2026-12-03 15:59:38 UTC  CROP  P02 P02_c01.jpg scan_box=443,192,761,268 size=700x167
2026-12-03 15:59:38 UTC  CROP  P03 P03_c01.jpg scan_box=426,519,918,619 size=700x142
2026-12-03 15:59:39 UTC  CROP  P04 P04_c01.jpg scan_box=213,664,620,754 size=700x155
2026-12-03 15:59:39 UTC  CROP  P06 P06_c01.jpg scan_box=1405,640,1564,703 size=700x277 on=G02
2026-12-03 15:59:39 UTC  CROP  P07 P07_c01.jpg scan_box=759,731,977,820 size=700x286 on=G02
2026-12-03 15:59:39 UTC  CROP  P10 P10_c01.jpg scan_box=548,968,794,1063 size=700x270
2026-12-03 15:59:39 UTC  CROP  P12 P12_c01.jpg scan_box=403,1060,547,1171 size=700x540
2026-12-03 15:59:40 UTC  CROP  P13 P13_c01.jpg scan_box=215,1152,549,1263 size=700x233
2026-12-03 15:59:40 UTC  CROP  P16 P16_c01.jpg scan_box=1394,1413,1560,1504 size=700x384
2026-12-03 15:59:40 UTC  CROP  P18 P18_c01.jpg scan_box=1053,1495,1611,1610 size=700x144
2026-12-03 15:59:40 UTC  CROP  P19 P19_c01.jpg scan_box=1343,1595,1588,1708 size=700x323
2026-12-03 15:59:41 UTC  CROP  P20 P20_c01.jpg scan_box=876,1697,1108,1806 size=700x329 on=G04
2026-12-03 15:59:41 UTC  CROP  P21 P21_c01.jpg scan_box=1484,1758,1597,1837 size=700x489 on=G04
2026-12-03 15:59:41 UTC  CROP  P28 P28_c01.jpg scan_box=1474,1974,1667,2056 size=700x297
2026-12-03 15:59:41 UTC  CROP  P29 P29_c01.jpg scan_box=847,2063,1207,2155 size=700x179
2026-12-03 15:59:41 UTC  CROP  P36 P36_c01.jpg scan_box=832,2241,968,2319 size=700x401
2026-12-03 15:59:41 UTC  CROP  P37 P37_c01.jpg scan_box=0,760,362,1055 size=700x570
2026-12-03 16:02:19 UTC  CROP  P18 P18_c02.jpg scan_box=238,1583,900,1708 size=700x132
2026-12-03 16:02:19 UTC  CROP  P37 P37_c02.jpg scan_box=131,736,414,952 size=700x534
2026-12-03 16:03:07 UTC  READINGS  places=17 letters=17 seen_sha256=2c356c7060d6bb3fcf440bd9b0fca02c01602a46fc6fa573ca98a92816131247
2026-12-03 16:06:39 UTC  APPLY  places=17 changed=11 page_sha256=0acc9385c423270aa7d6b982ec8339411723a2efce4b3d53b70c4ff8a76783e9 answers_sha256=55e6b750b15d1528992ca3acf514a8842c648149cd0d6406025688f347a540d8 unknown_commands=0
2026-12-03 16:06:39 UTC  DONE  all conditions hold
2026-12-03 16:29:00 UTC  DONE  all conditions hold
```
