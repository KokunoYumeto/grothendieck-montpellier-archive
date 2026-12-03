# How the run worked: Q157x5a_09_157-5_570

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_09_157-5_570

Page: cote 157-5, scan 570. Written by tools/done.py from out/progress.log, 2026-12-03 18:13:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:09:38 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=13
2026-12-03 18:10:09 UTC  CROP  P01 P01_c01.jpg scan_box=859,90,1021,186 size=700x415
2026-12-03 18:10:10 UTC  CROP  P03 P03_c01.jpg scan_box=859,509,957,577 size=700x486
2026-12-03 18:10:10 UTC  CROP  P04 P04_c01.jpg scan_box=411,636,547,753 size=700x602
2026-12-03 18:10:11 UTC  CROP  P04 P04_c02.jpg scan_box=532,649,722,725 size=700x280
2026-12-03 18:10:11 UTC  CROP  P07 P07_c01.jpg scan_box=1475,887,1608,973 size=700x453
2026-12-03 18:10:11 UTC  CROP  P08 P08_c01.jpg scan_box=477,1304,573,1370 size=700x481
2026-12-03 18:10:12 UTC  CROP  P08 P08_c02.jpg scan_box=1197,1206,1430,1288 size=700x246
2026-12-03 18:10:12 UTC  CROP  P12 P12_c01.jpg scan_box=1251,1916,1397,2017 size=700x484
2026-12-03 18:10:13 UTC  CROP  P12 P12_c02.jpg scan_box=1398,1857,1546,1945 size=700x416
2026-12-03 18:11:02 UTC  READINGS  places=6 letters=6 seen_sha256=b52932745b7de0ad60194a77b0c8513b0f94e05fb1b9e4805f3be13640ed77e2
2026-12-03 18:13:30 UTC  APPLY  places=6 changed=4 page_sha256=4a53801e634ba45634d6921705ae7bf610010d1a2babe646aa0d89785ee766ca answers_sha256=3370c60b2e14a79611a546d0f04878765eed871ea3db6d2aec8a4d1476b22a7c unknown_commands=0
2026-12-03 18:13:30 UTC  DONE  all conditions hold
```
