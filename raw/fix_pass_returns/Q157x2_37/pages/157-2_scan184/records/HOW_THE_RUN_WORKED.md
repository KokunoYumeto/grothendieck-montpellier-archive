# How the run worked: Q157x2_37_157-2_184

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_37_157-2_184

Page: cote 157-2, scan 184. Written by tools/done.py from out/progress.log, 2026-12-03 18:43:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:39:44 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=19
2026-12-03 18:40:25 UTC  CROP  P05 P05_c01.jpg scan_box=992,354,1169,441 size=700x344
2026-12-03 18:40:25 UTC  CROP  P05 P05_c02.jpg scan_box=1149,351,1291,445 size=700x463
2026-12-03 18:40:25 UTC  CROP  P10 P10_c01.jpg scan_box=1407,1080,1528,1155 size=700x434
2026-12-03 18:40:25 UTC  CROP  P12 P12_c01.jpg scan_box=912,1323,1121,1393 size=700x234
2026-12-03 18:40:25 UTC  CROP  P13 P13_c01.jpg scan_box=1457,1356,1530,1460 size=491x700
2026-12-03 18:40:25 UTC  CROP  P16 P16_c01.jpg scan_box=1099,1842,1225,1919 size=700x428
2026-12-03 18:40:26 UTC  CROP  P19 P19_c01.jpg scan_box=943,2197,1091,2285 size=700x416
2026-12-03 18:40:26 UTC  CROP  P06 P06_c01.jpg scan_box=1412,360,1544,441 size=700x430 on=G02
2026-12-03 18:41:51 UTC  READINGS  places=6 letters=6 seen_sha256=f165191bb13c6968fbc004e487201619d77e230ddfd8d354b00986656b679fbd
2026-12-03 18:43:13 UTC  APPLY  places=6 changed=4 page_sha256=f11e6bef4be1f973fb6a0846dc7fc24fec3d06df628c11a177698c4e05608ca0 answers_sha256=e25f33ef05bcee7b47eae39adb24c31f89de7af821b927351e160d5bb363f9d5 unknown_commands=0
2026-12-03 18:43:13 UTC  DONE  all conditions hold
```
