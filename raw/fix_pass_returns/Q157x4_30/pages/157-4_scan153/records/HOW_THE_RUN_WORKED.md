# How the run worked: Q157x4_30_157-4_153

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_30_157-4_153

Page: cote 157-4, scan 153. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:21 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=44
2026-12-03 15:56:45 UTC  CROP  P01 P01_c01.jpg scan_box=209,119,289,164 size=700x394
2026-12-03 15:56:45 UTC  CROP  P06 P06_c01.jpg scan_box=542,253,732,333 size=700x295
2026-12-03 15:56:45 UTC  CROP  P09 P09_c01.jpg scan_box=495,456,822,548 size=700x197
2026-12-03 15:56:46 UTC  CROP  P09 P09_c02.jpg scan_box=994,459,1342,535 size=700x153
2026-12-03 15:56:46 UTC  CROP  P13 P13_c01.jpg scan_box=1370,596,1625,661 size=700x178
2026-12-03 15:56:46 UTC  CROP  P18 P18_c01.jpg scan_box=824,939,1070,1037 size=700x279
2026-12-03 15:56:46 UTC  CROP  P19 P19_c01.jpg scan_box=1131,900,1550,997 size=700x162
2026-12-03 15:56:46 UTC  CROP  P20 P20_c01.jpg scan_box=584,1181,976,1283 size=700x182
2026-12-03 15:56:47 UTC  CROP  P20 P20_c02.jpg scan_box=974,1152,1207,1260 size=700x324
2026-12-03 15:56:47 UTC  CROP  P27 P27_c01.jpg scan_box=282,1640,399,1724 size=700x503
2026-12-03 15:56:47 UTC  CROP  P34 P34_c01.jpg scan_box=931,1978,1076,2035 size=700x275
2026-12-03 15:56:47 UTC  CROP  P35 P35_c01.jpg scan_box=1284,1959,1413,2033 size=700x402
2026-12-03 15:56:47 UTC  CROP  P40 P40_c01.jpg scan_box=326,2248,451,2316 size=700x381
2026-12-03 15:56:48 UTC  CROP  P42 P42_c01.jpg scan_box=340,2297,460,2349 size=700x303
2026-12-03 15:58:52 UTC  CROP  P20 P20_c03.jpg scan_box=279,1212,433,1290 size=700x355
2026-12-03 15:59:26 UTC  READINGS  places=12 letters=12 seen_sha256=1a00a6b8810999d34f5a6a660db46c099f257ea85a83ffa694ba8f9d4e1fbf58
2026-12-03 16:03:18 UTC  CROP  X01 X01_c01.jpg scan_box=1161,1070,1372,1149 size=700x262 on=G03
2026-12-03 16:03:18 UTC  CROP  P26 P26_c01.jpg scan_box=796,1484,1256,1583 size=700x151
2026-12-03 16:06:03 UTC  APPLY  places=12 changed=11 page_sha256=2951870ba237d3a0314de9a47e6d58101aa978a24aa7f7a909f68a1634904066 answers_sha256=0b6d9a4a2b0cc705091871c36a001684846b8a20849664cc96dda18d22fae59a unknown_commands=0
2026-12-03 16:06:03 UTC  DONE  all conditions hold
2026-12-03 16:06:56 UTC  DONE  all conditions hold
```
