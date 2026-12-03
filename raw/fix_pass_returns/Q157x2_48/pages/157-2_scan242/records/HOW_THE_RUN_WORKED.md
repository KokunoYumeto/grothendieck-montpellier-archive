# How the run worked: Q157x2_48_157-2_242

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_48_157-2_242

Page: cote 157-2, scan 242. Written by tools/done.py from out/progress.log, 2026-12-03 16:27:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:18:40 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=20
2026-12-03 16:20:05 UTC  CROP  P01 P01_c01.jpg scan_box=554,189,872,295 size=700x233
2026-12-03 16:20:05 UTC  CROP  P05 P05_c01.jpg scan_box=1140,310,1535,428 size=700x209
2026-12-03 16:20:05 UTC  CROP  P08 P08_c01.jpg scan_box=695,524,832,622 size=700x501
2026-12-03 16:20:06 UTC  CROP  P11 P11_c01.jpg scan_box=569,725,847,841 size=700x292
2026-12-03 16:20:06 UTC  CROP  P12 P12_c01.jpg scan_box=796,743,1282,874 size=700x189 on=G01
2026-12-03 16:20:06 UTC  CROP  P12 P12_c02.jpg scan_box=1281,1414,1659,1616 size=700x374
2026-12-03 16:20:06 UTC  CROP  P13 P13_c01.jpg scan_box=1078,1634,1394,1747 size=700x250
2026-12-03 16:20:06 UTC  CROP  P16 P16_c01.jpg scan_box=806,1755,1081,1888 size=700x339
2026-12-03 16:20:06 UTC  CROP  P19 P19_c01.jpg scan_box=1097,1838,1442,1952 size=700x231
2026-12-03 16:21:14 UTC  CROP  P08 P08_c02.jpg scan_box=612,459,955,637 size=700x363
2026-12-03 16:21:14 UTC  CROP  P01 P01_c02.jpg scan_box=1279,172,1472,252 size=700x290
2026-12-03 16:21:52 UTC  READINGS  places=8 letters=8 seen_sha256=2e614e3c987d44adb989dcb01444ae4dbfce25fd9152b9cd2fe2c325250371c7
2026-12-03 16:24:02 UTC  CROP  X01 X01_c01.jpg scan_box=1349,331,1504,395 size=700x289 on=G01
2026-12-03 16:24:03 UTC  CROP  X02 X02_c01.jpg scan_box=689,479,890,594 size=700x400 on=G01
2026-12-03 16:27:03 UTC  APPLY  places=8 changed=8 page_sha256=30ee4092df6a24d36b6da4320e69542ef1ab8198d5df0fd5e857b3a5ce83c15d answers_sha256=583ca857477f16919e2d475cc98d704d0547e108c9f0ee19af94a934193af1d6 unknown_commands=0
2026-12-03 16:27:03 UTC  DONE  all conditions hold
2026-12-03 16:27:41 UTC  DONE  all conditions hold
```
