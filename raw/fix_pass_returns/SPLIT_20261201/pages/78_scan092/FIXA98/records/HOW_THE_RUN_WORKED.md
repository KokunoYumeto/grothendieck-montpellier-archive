# How the run worked: FIXA98_78_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA98_78_092

Page: cote 78, scan 92. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:28:17 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=7
2026-12-01 15:28:32 UTC  CROP  P02 P02_c01.jpg scan_box=1360,69,1433,158 size=574x700
2026-12-01 15:28:32 UTC  CROP  P03 P03_c01.jpg scan_box=1206,123,1323,226 size=700x616
2026-12-01 15:28:32 UTC  CROP  P04 P04_c01.jpg scan_box=499,192,643,282 size=700x437
2026-12-01 15:28:32 UTC  CROP  P04 P04_c02.jpg scan_box=840,220,927,281 size=700x491
2026-12-01 15:28:33 UTC  CROP  P04 P04_c03.jpg scan_box=1363,196,1534,299 size=700x422
2026-12-01 15:28:33 UTC  CROP  P04 P04_c04.jpg scan_box=509,266,813,335 size=700x159
2026-12-01 15:28:34 UTC  CROP  P05 P05_c01.jpg scan_box=537,379,1114,465 size=700x104
2026-12-01 15:28:35 UTC  CROP  P05 P05_c02.jpg scan_box=526,481,632,545 size=700x423
2026-12-01 15:28:35 UTC  CROP  P05 P05_c03.jpg scan_box=519,556,616,639 size=700x599
2026-12-01 15:28:36 UTC  CROP  P05 P05_c04.jpg scan_box=1231,637,1521,724 size=700x210
2026-12-01 15:28:36 UTC  CROP  P05 P05_c05.jpg scan_box=1366,525,1633,681 size=700x409 on=page.jpg
2026-12-01 15:28:37 UTC  CROP  P06 P06_c01.jpg scan_box=427,706,814,807 size=700x183
2026-12-01 15:28:37 UTC  CROP  P07 P07_c01.jpg scan_box=886,705,1062,798 size=700x370
2026-12-01 15:28:37 UTC  CROP  P08 P08_c01.jpg scan_box=842,810,1182,875 size=700x134
2026-12-01 15:28:38 UTC  CROP  P08 P08_c02.jpg scan_box=847,879,1117,946 size=700x174
2026-12-01 15:29:02 UTC  READINGS  places=7 letters=11 seen_sha256=05ad8a37d37763db1ef3dee773a6010a20de0550469030a3935bbc1f3beec987
2026-12-01 15:29:20 UTC  CROP  P04 P04_c05.jpg scan_box=561,211,618,273 size=644x700
2026-12-01 15:29:21 UTC  CROP  P04 P04_c06.jpg scan_box=279,268,400,332 size=700x370
2026-12-01 15:29:22 UTC  CROP  P05 P05_c06.jpg scan_box=819,390,1006,462 size=700x270
2026-12-01 15:29:22 UTC  CROP  P05 P05_c07.jpg scan_box=1238,632,1309,709 size=645x700
2026-12-01 15:29:23 UTC  CROP  P06 P06_c02.jpg scan_box=610,704,830,808 size=700x331
2026-12-01 15:30:23 UTC  APPLY  places=7 changed=4 page_sha256=dddc5f03cf3d8de8f471f1897854b4e5aeddd452ead093981c02e5bfbd8114ec answers_sha256=c4ea7561cdfedc8009e4dffb14720d8db0bb198b06df5c2fd535e1d3941a9264 unknown_commands=0
2026-12-01 15:30:23 UTC  DONE  all conditions hold
2026-12-01 15:38:53 UTC  DONE  all conditions hold
```
