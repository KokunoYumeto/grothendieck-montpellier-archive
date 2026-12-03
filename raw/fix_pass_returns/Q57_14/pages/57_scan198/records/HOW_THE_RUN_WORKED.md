# How the run worked: Q57_14_57_198

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_14_57_198

Page: cote 57, scan 198. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:22:48 UTC  PLACES  places=9 pictures=2 his=0 placed_by_map=10
2026-12-03 14:24:41 UTC  CROP  P01 P01_c01.jpg scan_box=544,66,606,131 size=668x700
2026-12-03 14:24:41 UTC  CROP  P03 P03_c01.jpg scan_box=827,206,988,273 size=700x291
2026-12-03 14:24:41 UTC  CROP  P05 P05_c01.jpg scan_box=480,250,679,310 size=700x211
2026-12-03 14:24:41 UTC  CROP  P06 P06_c01.jpg scan_box=351,305,419,352 size=700x484
2026-12-03 14:24:41 UTC  CROP  P06 P06_c02.jpg scan_box=855,294,1082,372 size=700x241
2026-12-03 14:24:41 UTC  CROP  P08 P08_c01.jpg scan_box=334,391,730,471 size=700x141
2026-12-03 14:24:41 UTC  CROP  P08 P08_c02.jpg scan_box=869,396,1043,468 size=700x290
2026-12-03 14:24:42 UTC  CROP  P09 P09_c01.jpg scan_box=1070,459,1304,547 size=700x263
2026-12-03 14:24:42 UTC  CROP  P09 P09_c02.jpg scan_box=1472,463,1624,547 size=700x387
2026-12-03 14:24:42 UTC  CROP  P10 P10_c01.jpg scan_box=271,589,615,702 size=700x230
2026-12-03 14:24:42 UTC  CROP  P10 P10_c02.jpg scan_box=657,579,977,828 size=700x545
2026-12-03 14:24:42 UTC  CROP  P10 P10_c03.jpg scan_box=1032,586,1346,718 size=700x294
2026-12-03 14:24:43 UTC  CROP  P10 P10_c04.jpg scan_box=1349,580,1624,689 size=700x277
2026-12-03 14:24:43 UTC  CROP  P10 P10_c05.jpg scan_box=316,869,746,983 size=700x186
2026-12-03 14:24:43 UTC  CROP  P10 P10_c06.jpg scan_box=1225,855,1720,1011 size=700x221
2026-12-03 14:26:01 UTC  READINGS  places=9 letters=18 seen_sha256=2ae7a5dcef4f131a6a06a1c0c9636e89bb22c28796fe14feb8163dc8cd60fb5c
2026-12-03 14:27:40 UTC  CROP  X01 X01_c01.jpg scan_box=935,100,1010,144 size=700x411 on=G01
2026-12-03 14:28:45 UTC  APPLY  places=9 changed=7 page_sha256=216e0076184d3a087fc071c8d8c9aade6a010abd2462f2db37bbd9bdce9ae2ec answers_sha256=2c11f2d4b3026ccb9c96328771e839e5ce1a83ec09a279954fbf3e0fca954092 unknown_commands=0
2026-12-03 14:28:45 UTC  DONE  all conditions hold
2026-12-03 14:44:36 UTC  DONE  all conditions hold
2026-12-03 14:50:05 UTC  DONE  all conditions hold
```
