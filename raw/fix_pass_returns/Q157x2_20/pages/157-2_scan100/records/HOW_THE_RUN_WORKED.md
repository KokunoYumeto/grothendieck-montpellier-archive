# How the run worked: Q157x2_20_157-2_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_20_157-2_100

Page: cote 157-2, scan 100. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 11 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:37 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=27
2026-12-03 15:33:34 UTC  CROP  P01 P01_c01.jpg scan_box=682,20,759,72 size=700x473
2026-12-03 15:33:35 UTC  CROP  P02 P02_c01.jpg scan_box=851,144,995,186 size=700x204
2026-12-03 15:33:35 UTC  CROP  P03 P03_c01.jpg scan_box=400,213,560,278 size=700x284
2026-12-03 15:33:36 UTC  CROP  P05 P05_c01.jpg scan_box=414,491,535,556 size=700x376
2026-12-03 15:33:36 UTC  CROP  P06 P06_c01.jpg scan_box=569,465,971,576 size=700x193
2026-12-03 15:33:37 UTC  CROP  P08 P08_c01.jpg scan_box=1288,540,1451,590 size=700x215
2026-12-03 15:33:37 UTC  CROP  P09 P09_c01.jpg scan_box=1298,622,1377,669 size=700x416
2026-12-03 15:33:38 UTC  CROP  P11 P11_c01.jpg scan_box=1318,849,1525,929 size=700x271
2026-12-03 15:33:38 UTC  CROP  P13 P13_c01.jpg scan_box=724,1059,885,1112 size=700x230
2026-12-03 15:33:39 UTC  CROP  P17 P17_c01.jpg scan_box=383,1413,485,1469 size=700x384
2026-12-03 15:33:40 UTC  CROP  P18 P18_c01.jpg scan_box=1227,1344,1527,1419 size=700x175
2026-12-03 15:33:40 UTC  CROP  P22 P22_c01.jpg scan_box=802,1888,1007,1962 size=700x253
2026-12-03 15:33:41 UTC  CROP  P23 P23_c01.jpg scan_box=290,1967,789,2072 size=700x147
2026-12-03 15:33:41 UTC  CROP  P24 P24_c01.jpg scan_box=1031,1995,1295,2093 size=700x260
2026-12-03 15:33:42 UTC  CROP  P25 P25_c01.jpg scan_box=267,2124,688,2267 size=700x238
2026-12-03 15:33:43 UTC  CROP  P26 P26_c01.jpg scan_box=1377,2102,1641,2204 size=700x270
2026-12-03 15:33:43 UTC  CROP  P27 P27_c01.jpg scan_box=286,2252,447,2332 size=700x348
2026-12-03 15:33:44 UTC  CROP  P28 P28_c01.jpg scan_box=48,2139,391,2340 size=700x410 on=G04
2026-12-03 15:33:45 UTC  CROP  P28 P28_c02.jpg scan_box=361,2110,683,2335 size=700x489 on=G04
2026-12-03 15:35:46 UTC  READINGS  places=18 letters=18 seen_sha256=282d6a700ac7b090c20dfb6624f4d0de3492cb0ee63cf8434a2093b5243eaed2
2026-12-03 15:38:35 UTC  APPLY  places=18 changed=15 page_sha256=f75ee63f2399627f4c0380504be6d8515659f79f3c0f2dfe2889596ee6c5000d answers_sha256=506c76c84da340ad994e3f95c039ebeec3604421911a2e24eb023781a4c4863d unknown_commands=0
2026-12-03 15:38:36 UTC  DONE  all conditions hold
2026-12-03 15:49:38 UTC  DONE  all conditions hold
```
