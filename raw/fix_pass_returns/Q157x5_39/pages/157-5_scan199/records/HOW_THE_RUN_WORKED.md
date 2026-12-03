# How the run worked: Q157x5_39_157-5_199

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_39_157-5_199

Page: cote 157-5, scan 199. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:14 UTC.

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
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:19 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-03 15:49:34 UTC  CROP  P01 P01_c01.jpg scan_box=387,134,967,328 size=700x234
2026-12-03 15:49:34 UTC  CROP  P01 P01_c02.jpg scan_box=1096,142,1596,286 size=700x202
2026-12-03 15:49:35 UTC  CROP  P03 P03_c01.jpg scan_box=1062,454,1444,583 size=700x236
2026-12-03 15:49:35 UTC  CROP  P03 P03_c02.jpg scan_box=242,634,570,848 size=700x457
2026-12-03 15:49:35 UTC  CROP  P04 P04_c01.jpg scan_box=722,752,1116,899 size=700x261
2026-12-03 15:49:36 UTC  CROP  P07 P07_c01.jpg scan_box=418,1070,705,1168 size=700x239
2026-12-03 15:49:36 UTC  CROP  P08 P08_c01.jpg scan_box=270,1148,593,1255 size=700x232
2026-12-03 15:49:37 UTC  CROP  P10 P10_c01.jpg scan_box=709,1602,877,1695 size=700x388
2026-12-03 15:49:37 UTC  CROP  P11 P11_c01.jpg scan_box=947,1744,1449,1833 size=700x124
2026-12-03 15:49:37 UTC  CROP  P12 P12_c01.jpg scan_box=273,1830,686,1951 size=700x205
2026-12-03 15:49:38 UTC  CROP  P12 P12_c02.jpg scan_box=754,1805,1216,1919 size=700x173
2026-12-03 15:49:38 UTC  CROP  P14 P14_c01.jpg scan_box=274,2121,612,2252 size=700x271
2026-12-03 15:49:38 UTC  CROP  P15 P15_c01.jpg scan_box=795,2167,1000,2255 size=700x300 on=G04
2026-12-03 15:49:38 UTC  CROP  P17 P17_c01.jpg scan_box=8,2232,216,2356 size=700x417 on=page.jpg
2026-12-03 15:51:28 UTC  READINGS  places=11 letters=11 seen_sha256=e1030093733bfada036a8f6ed6cfc225a51e5a6c60edb16a47fc1b6532f4977c
2026-12-03 15:52:31 UTC  CROP  P17 P17_c02.jpg scan_box=274,1371,514,1512 size=700x411 on=G02
2026-12-03 15:52:31 UTC  CROP  X01 X01_c01.jpg scan_box=955,956,1608,1104 size=700x159 on=G02
2026-12-03 15:56:36 UTC  APPLY  places=11 changed=10 page_sha256=41bce9f4f4a6dfe9942d7763ce6fba8c51df1e1e9acddea008f16cc951d860bc answers_sha256=44b5391ec303c9d48263b15a1dcf336837131ab0c41bf1808dad0b298f3517e3 unknown_commands=0
2026-12-03 15:56:36 UTC  DONE  all conditions hold
2026-12-03 15:58:49 UTC  DONE  all conditions hold
2026-12-03 16:06:14 UTC  DONE  all conditions hold
```
