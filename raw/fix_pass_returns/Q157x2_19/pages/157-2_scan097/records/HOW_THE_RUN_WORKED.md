# How the run worked: Q157x2_19_157-2_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_19_157-2_097

Page: cote 157-2, scan 97. Written by tools/done.py from out/progress.log, 2026-12-03 16:27:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:12:56 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=32
2026-12-03 16:14:54 UTC  CROP  P01 P01_c01.jpg scan_box=1381,15,1612,119 size=700x315 on=page.jpg
2026-12-03 16:14:54 UTC  CROP  P04 P04_c01.jpg scan_box=1285,250,1353,314 size=700x659
2026-12-03 16:14:54 UTC  CROP  P07 P07_c01.jpg scan_box=828,457,1016,524 size=700x249
2026-12-03 16:14:54 UTC  CROP  P10 P10_c01.jpg scan_box=787,626,1262,715 size=700x131
2026-12-03 16:14:55 UTC  CROP  P11 P11_c01.jpg scan_box=813,702,887,766 size=700x605
2026-12-03 16:14:55 UTC  CROP  P13 P13_c01.jpg scan_box=837,760,1248,839 size=700x135
2026-12-03 16:14:55 UTC  CROP  P13 P13_c02.jpg scan_box=1172,763,1639,839 size=700x114
2026-12-03 16:14:55 UTC  CROP  P14 P14_c01.jpg scan_box=227,866,303,945 size=673x700
2026-12-03 16:14:55 UTC  CROP  P17 P17_c01.jpg scan_box=622,1163,830,1224 size=700x205
2026-12-03 16:14:56 UTC  CROP  P21 P21_c01.jpg scan_box=554,1409,664,1490 size=700x515
2026-12-03 16:14:56 UTC  CROP  P23 P23_c01.jpg scan_box=640,1594,831,1716 size=700x447
2026-12-03 16:14:56 UTC  CROP  P23 P23_c02.jpg scan_box=837,1586,940,1651 size=700x442
2026-12-03 16:14:56 UTC  CROP  P27 P27_c01.jpg scan_box=1312,1842,1415,1907 size=700x442
2026-12-03 16:14:56 UTC  CROP  P29 P29_c01.jpg scan_box=837,2062,1049,2129 size=700x221
2026-12-03 16:14:56 UTC  CROP  P30 P30_c01.jpg scan_box=213,2129,311,2204 size=700x536
2026-12-03 16:14:57 UTC  CROP  P32 P32_c01.jpg scan_box=589,2285,791,2335 size=700x173
2026-12-03 16:14:57 UTC  CROP  P32 P32_c02.jpg scan_box=757,2277,1046,2337 size=700x145
2026-12-03 16:14:57 UTC  CROP  P33 P33_c01.jpg scan_box=13,416,248,651 size=700x700
2026-12-03 16:14:57 UTC  CROP  P36 P36_c01.jpg scan_box=2,915,285,1176 size=700x646 on=G02
2026-12-03 16:17:45 UTC  READINGS  places=16 letters=16 seen_sha256=076a9b361fc62c1f3e5466505098a972268e356e27531b25b1b1dac0665c95b0
2026-12-03 16:27:28 UTC  APPLY  places=16 changed=10 page_sha256=5fde6433673d7346d6b2e254105545c34177952dcaf8a310cb40b1cb9b953b2e answers_sha256=c7af32bc1cb9658875d43e502fd0d6429f975e4d39180ac6e68dbaf1a076b9f7 unknown_commands=0
2026-12-03 16:27:29 UTC  DONE  all conditions hold
```
