# How the run worked: Q157x2_87_157-2_433

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_87_157-2_433

Page: cote 157-2, scan 433. Written by tools/done.py from out/progress.log, 2026-12-03 15:41:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:02 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=11
2026-12-03 15:37:59 UTC  CROP  P01 P01_c01.jpg scan_box=1071,78,1297,132 size=700x167
2026-12-03 15:38:00 UTC  CROP  P02 P02_c01.jpg scan_box=877,83,1081,128 size=700x154
2026-12-03 15:38:00 UTC  CROP  P03 P03_c01.jpg scan_box=799,85,863,128 size=700x470
2026-12-03 15:38:01 UTC  CROP  P04 P04_c01.jpg scan_box=1099,214,1300,292 size=700x272
2026-12-03 15:38:02 UTC  CROP  P07 P07_c01.jpg scan_box=472,1062,684,1126 size=700x211 on=page.jpg
2026-12-03 15:38:45 UTC  CROP  P08 P08_c01.jpg scan_box=416,1114,584,1163 size=700x204 on=page.jpg
2026-12-03 15:38:46 UTC  CROP  P09 P09_c01.jpg scan_box=416,1151,584,1196 size=700x188 on=page.jpg
2026-12-03 15:38:47 UTC  CROP  P10 P10_c01.jpg scan_box=416,1185,584,1233 size=700x200 on=page.jpg
2026-12-03 15:38:48 UTC  CROP  P11 P11_c01.jpg scan_box=416,1222,584,1267 size=700x188 on=page.jpg
2026-12-03 15:38:48 UTC  CROP  P12 P12_c01.jpg scan_box=416,1259,584,1304 size=700x188 on=page.jpg
2026-12-03 15:39:33 UTC  READINGS  places=10 letters=10 seen_sha256=03bf7b8059f96a7ddfa9adb2ca2993ad699e5628e3e655a498a631b12823aef1
2026-12-03 15:40:06 UTC  CROP  P01 P01_c02.jpg scan_box=710,1077,1402,1118 size=700x41 on=page.jpg
2026-12-03 15:40:06 UTC  CROP  P02 P02_c02.jpg scan_box=1003,81,1082,126 size=700x399
2026-12-03 15:41:03 UTC  APPLY  places=10 changed=2 page_sha256=431756fe0a0b801c7cc5f4a251974fb10b423fe166e52d94a38a7662a4aa2883 answers_sha256=e41d8c83e282f996ee3c6fea7eed09fba5299dddc3f07043c02e6f477c278412 unknown_commands=0
2026-12-03 15:41:03 UTC  DONE  all conditions hold
```
