# How the run worked: Q157x4_30_157-4_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_30_157-4_150

Page: cote 157-4, scan 150. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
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
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:34 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=31
2026-12-03 15:42:40 UTC  CROP  P02 P02_c01.jpg scan_box=590,162,738,227 size=700x307
2026-12-03 15:42:41 UTC  CROP  P03 P03_c01.jpg scan_box=789,152,920,207 size=700x294
2026-12-03 15:42:41 UTC  CROP  P04 P04_c01.jpg scan_box=1115,135,1275,212 size=700x337
2026-12-03 15:42:42 UTC  CROP  P06 P06_c01.jpg scan_box=1159,229,1582,307 size=700x129
2026-12-03 15:42:42 UTC  CROP  P07 P07_c01.jpg scan_box=221,342,295,404 size=700x586
2026-12-03 15:42:42 UTC  CROP  P08 P08_c01.jpg scan_box=428,358,849,442 size=700x140
2026-12-03 15:42:42 UTC  CROP  P08 P08_c02.jpg scan_box=908,351,1315,435 size=700x144
2026-12-03 15:42:43 UTC  CROP  P08 P08_c03.jpg scan_box=532,436,817,487 size=700x125
2026-12-03 15:42:43 UTC  CROP  P09 P09_c01.jpg scan_box=609,467,1058,526 size=700x92
2026-12-03 15:42:43 UTC  CROP  P11 P11_c01.jpg scan_box=240,644,398,700 size=700x248
2026-12-03 15:42:44 UTC  CROP  P16 P16_c01.jpg scan_box=660,1060,1182,1130 size=700x94
2026-12-03 15:42:44 UTC  CROP  P17 P17_c01.jpg scan_box=337,1134,705,1213 size=700x150
2026-12-03 15:42:44 UTC  CROP  P19 P19_c01.jpg scan_box=662,1212,911,1303 size=700x256
2026-12-03 15:42:44 UTC  CROP  P19 P19_c02.jpg scan_box=912,1298,1153,1431 size=700x386
2026-12-03 15:42:44 UTC  CROP  P24 P24_c01.jpg scan_box=1082,1499,1478,1609 size=700x194
2026-12-03 15:43:58 UTC  READINGS  places=12 letters=12 seen_sha256=7adf3abcb674d568a38010a0e213e9dbff9d86ef1a5b5735f47e4db95813220e
2026-12-03 15:45:22 UTC  CROP  X01 X01_c01.jpg scan_box=918,1726,1078,1793 size=700x293 on=G05
2026-12-03 15:46:55 UTC  APPLY  places=12 changed=7 page_sha256=11a8d5799944f108d3808f6224efdbde85e5a6f7964502b41f80e291963582b0 answers_sha256=3f15b140a82bbb28b5d54173c478be53a05674d54da38923870c9ba5b992876d unknown_commands=0
2026-12-03 15:46:55 UTC  DONE  all conditions hold
2026-12-03 16:06:56 UTC  DONE  all conditions hold
```
