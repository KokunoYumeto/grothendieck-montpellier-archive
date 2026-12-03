# How the run worked: Q157x5_50_157-5_253

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_50_157-5_253

Page: cote 157-5, scan 253. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:53 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=42
2026-12-03 15:34:35 UTC  CROP  P06 P06_c01.jpg scan_box=1394,207,1601,291 size=700x284
2026-12-03 15:34:36 UTC  CROP  P12 P12_c01.jpg scan_box=1066,491,1320,575 size=700x231
2026-12-03 15:34:36 UTC  CROP  P13 P13_c01.jpg scan_box=257,620,405,770 size=691x700
2026-12-03 15:34:37 UTC  CROP  P15 P15_c01.jpg scan_box=913,558,1208,661 size=700x244
2026-12-03 15:34:38 UTC  CROP  P16 P16_c01.jpg scan_box=805,700,958,790 size=700x412
2026-12-03 15:34:39 UTC  CROP  P17 P17_c01.jpg scan_box=1301,660,1489,773 size=700x421
2026-12-03 15:34:40 UTC  CROP  P23 P23_c01.jpg scan_box=914,970,991,1081 size=486x700
2026-12-03 15:34:42 UTC  CROP  P26 P26_c01.jpg scan_box=1283,1153,1417,1247 size=700x491
2026-12-03 15:34:42 UTC  CROP  P27 P27_c01.jpg scan_box=532,1333,631,1422 size=700x629
2026-12-03 15:34:43 UTC  CROP  P29 P29_c01.jpg scan_box=1340,1253,1504,1352 size=700x423
2026-12-03 15:34:44 UTC  CROP  P34 P34_c01.jpg scan_box=940,1565,1166,1698 size=700x412
2026-12-03 15:34:45 UTC  CROP  P36 P36_c01.jpg scan_box=964,1664,1225,1757 size=700x249
2026-12-03 15:34:45 UTC  CROP  P40 P40_c01.jpg scan_box=458,2007,1145,2163 size=700x159
2026-12-03 15:34:46 UTC  CROP  P42 P42_c01.jpg scan_box=1319,2187,1655,2305 size=700x246
2026-12-03 15:36:16 UTC  CROP  X01 X01_c01.jpg scan_box=1437,1331,1590,1428 size=700x444 on=G03
2026-12-03 15:36:17 UTC  CROP  P37 P37_c01.jpg scan_box=312,1842,989,1997 size=700x160 on=G04
2026-12-03 15:36:50 UTC  READINGS  places=14 letters=14 seen_sha256=ccba38712378abd2fe14c2367331aceb8363e7b4c90962cf5642896cb764d46f
2026-12-03 15:38:57 UTC  APPLY  places=14 changed=12 page_sha256=9c8fcd6192863ba5779d46973e41c95a7f6d895be0dd37719140e3355ec52ff8 answers_sha256=fdba9d84f3b4da21ade412b4b2592eaed823b05bc75d39bbec853fa286b7a0ca unknown_commands=0
2026-12-03 15:38:57 UTC  DONE  all conditions hold
2026-12-03 16:00:32 UTC  DONE  all conditions hold
```
