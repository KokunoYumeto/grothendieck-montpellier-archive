# How the run worked: Q157x3_58_157-3_291

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_58_157-3_291

Page: cote 157-3, scan 291. Written by tools/done.py from out/progress.log, 2026-12-03 20:15:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:13:40 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=20
2026-12-03 20:13:50 UTC  CROP  P01 P01_c01.jpg scan_box=280,201,626,312 size=700x225
2026-12-03 20:13:50 UTC  CROP  P04 P04_c01.jpg scan_box=525,487,901,765 size=700x518
2026-12-03 20:13:50 UTC  CROP  P07 P07_c01.jpg scan_box=1409,626,1676,784 size=700x414
2026-12-03 20:13:50 UTC  CROP  P11 P11_c01.jpg scan_box=1111,977,1441,1098 size=700x257
2026-12-03 20:13:50 UTC  CROP  P12 P12_c01.jpg scan_box=566,1128,1009,1290 size=700x256
2026-12-03 20:13:51 UTC  CROP  P12 P12_c02.jpg scan_box=999,1094,1475,1233 size=700x204
2026-12-03 20:13:51 UTC  CROP  P18 P18_c01.jpg scan_box=784,1768,986,1876 size=700x374
2026-12-03 20:13:51 UTC  CROP  P17 P17_c01.jpg scan_box=1007,1503,1656,1655 size=700x164
2026-12-03 20:14:05 UTC  READINGS  places=6 letters=6 seen_sha256=ad3e1286d75dc94dc36612d9c4188a3403113f8a4a2fc4f7437bd915e694c968
2026-12-03 20:14:18 UTC  CROP  X01 X01_c01.jpg scan_box=168,1172,303,1289 size=700x607 on=G03
2026-12-03 20:14:18 UTC  CROP  X02 X02_c01.jpg scan_box=192,1701,409,1815 size=700x368 on=G04
2026-12-03 20:15:09 UTC  APPLY  places=6 changed=5 page_sha256=c8adc0e309c120bbd0443c45b43acf5abbfb70bcc385178036b2f689a8f8d6ae answers_sha256=049501d26d697c225ef743508bc38bbbe018bba96ab52b0e9a907c6544f155a1 unknown_commands=0
2026-12-03 20:15:09 UTC  DONE  all conditions hold
2026-12-03 20:15:23 UTC  DONE  all conditions hold
```
