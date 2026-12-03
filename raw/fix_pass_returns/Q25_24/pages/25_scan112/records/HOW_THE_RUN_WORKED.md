# How the run worked: Q25_24_25_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_24_25_112

Page: cote 25, scan 112. Written by tools/done.py from out/progress.log, 2026-12-03 20:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:14:03 UTC  PLACES  places=4 pictures=7 his=0 placed_by_map=16
2026-12-03 20:14:15 UTC  CROP  P01 P01_c01.jpg scan_box=805,94,962,176 size=700x366
2026-12-03 20:14:15 UTC  CROP  P08 P08_c01.jpg scan_box=421,886,686,957 size=700x188
2026-12-03 20:14:15 UTC  CROP  P11 P11_c01.jpg scan_box=164,1145,331,1233 size=700x369
2026-12-03 20:14:15 UTC  CROP  P15 P15_c01.jpg scan_box=1058,1867,1313,1949 size=700x225
2026-12-03 20:14:15 UTC  CROP  P03 P03_c01.jpg scan_box=643,452,796,535 size=700x380
2026-12-03 20:14:15 UTC  CROP  P02 P02_c01.jpg scan_box=1378,318,1443,367 size=700x528 on=G02
2026-12-03 20:14:23 UTC  READINGS  places=4 letters=4 seen_sha256=b2d0949522702a47a4475ef11e5ea388dbcf1e2530a2ec6dcfda00b262577a6d
2026-12-03 20:14:28 UTC  CROP  X01 X01_c01.jpg scan_box=1302,322,1474,367 size=700x183 on=G02
2026-12-03 20:14:28 UTC  CROP  X02 X02_c01.jpg scan_box=152,1720,275,1803 size=700x472 on=G06
2026-12-03 20:14:50 UTC  APPLY  places=4 changed=6 page_sha256=eff5753aed6e4291d0e2e472833650f353e051298342486d1ea33ff3f3fedafe answers_sha256=735971a442727816a9a77b326febd5cca01ec088d0ae66ec633783d2e8421cf7 unknown_commands=0
2026-12-03 20:14:50 UTC  DONE  all conditions hold
2026-12-03 20:19:20 UTC  DONE  all conditions hold
```
