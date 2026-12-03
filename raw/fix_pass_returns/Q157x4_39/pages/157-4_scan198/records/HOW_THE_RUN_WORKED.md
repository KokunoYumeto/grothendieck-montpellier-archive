# How the run worked: Q157x4_39_157-4_198

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_39_157-4_198

Page: cote 157-4, scan 198. Written by tools/done.py from out/progress.log, 2026-12-03 17:43:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:34:14 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=24
2026-12-03 17:35:52 UTC  CROP  P05 P05_c01.jpg scan_box=1087,168,1425,262 size=700x195
2026-12-03 17:35:53 UTC  CROP  P07 P07_c01.jpg scan_box=260,617,353,698 size=700x610
2026-12-03 17:35:53 UTC  CROP  P07 P07_c02.jpg scan_box=1309,504,1430,561 size=700x330
2026-12-03 17:35:53 UTC  CROP  P09 P09_c01.jpg scan_box=1248,652,1427,751 size=700x387
2026-12-03 17:35:53 UTC  CROP  P10 P10_c01.jpg scan_box=1449,648,1545,725 size=700x561
2026-12-03 17:35:54 UTC  CROP  P11 P11_c01.jpg scan_box=267,818,503,897 size=700x234
2026-12-03 17:35:54 UTC  CROP  P14 P14_c01.jpg scan_box=554,1069,790,1191 size=700x362
2026-12-03 17:35:54 UTC  CROP  P16 P16_c01.jpg scan_box=791,1458,890,1532 size=700x523
2026-12-03 17:35:54 UTC  CROP  P17 P17_c01.jpg scan_box=590,1528,869,1654 size=700x316
2026-12-03 17:35:55 UTC  CROP  P18 P18_c01.jpg scan_box=1062,1490,1262,1594 size=700x364
2026-12-03 17:35:55 UTC  CROP  P19 P19_c01.jpg scan_box=523,1650,592,1756 size=456x700 on=G04
2026-12-03 17:35:55 UTC  CROP  P22 P22_c01.jpg scan_box=635,1789,967,1914 size=700x264
2026-12-03 17:35:55 UTC  CROP  P24 P24_c01.jpg scan_box=573,2167,715,2267 size=700x493
2026-12-03 17:38:11 UTC  CROP  X01 X01_c01.jpg scan_box=415,1484,723,1582 size=700x223 on=G03
2026-12-03 17:38:11 UTC  READINGS  places=12 letters=12 seen_sha256=caefd4a77e42da90caf0316878b77e6863f01586134834cad5590c7f1c6964da
2026-12-03 17:40:54 UTC  CROP  X02 X02_c01.jpg scan_box=534,1281,613,1366 size=651x700 on=G04
2026-12-03 17:42:34 UTC  APPLY  places=12 changed=13 page_sha256=86703d435ecf509317ffc3c13e9d8ca25e8483f8708464fcecde8793ea899afa answers_sha256=ee162f3d88110354c1d3a54568e75e0ebcc09f221f1170dc8b42580da7762c65 unknown_commands=0
2026-12-03 17:42:34 UTC  DONE  all conditions hold
2026-12-03 17:43:06 UTC  DONE  all conditions hold
```
