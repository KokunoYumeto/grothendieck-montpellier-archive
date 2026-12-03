# How the run worked: Q157x3_57_157-3_282

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_57_157-3_282

Page: cote 157-3, scan 282. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:39:27 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=21
2026-12-03 20:39:52 UTC  CROP  P01 P01_c01.jpg scan_box=839,88,1097,169 size=700x220
2026-12-03 20:39:52 UTC  CROP  P05 P05_c01.jpg scan_box=1171,293,1629,436 size=700x219
2026-12-03 20:39:52 UTC  CROP  P06 P06_c01.jpg scan_box=1311,474,1527,541 size=700x217
2026-12-03 20:39:52 UTC  CROP  P09 P09_c01.jpg scan_box=1273,837,1449,924 size=700x346
2026-12-03 20:39:52 UTC  CROP  P10 P10_c01.jpg scan_box=437,1106,578,1192 size=700x427
2026-12-03 20:39:52 UTC  CROP  P11 P11_c01.jpg scan_box=1318,1039,1493,1122 size=700x332
2026-12-03 20:39:52 UTC  CROP  P13 P13_c01.jpg scan_box=1174,1125,1571,1233 size=700x190
2026-12-03 20:39:53 UTC  CROP  P20 P20_c01.jpg scan_box=736,2243,1142,2340 size=700x167
2026-12-03 20:39:53 UTC  CROP  P20 P20_c02.jpg scan_box=1194,2007,1670,2261 size=700x374
2026-12-03 20:39:53 UTC  CROP  P21 P21_c01.jpg scan_box=1234,2200,1590,2305 size=700x206
2026-12-03 20:39:53 UTC  CROP  P19 P19_c01.jpg scan_box=964,1855,1231,1945 size=700x236
2026-12-03 20:40:09 UTC  READINGS  places=9 letters=9 seen_sha256=2c98232a6746458970bcc6df8dc72bb6e797e341908960a745a99d6d34b24473
2026-12-03 20:40:15 UTC  CROP  X01 X01_c01.jpg scan_box=716,2048,995,2136 size=700x221 on=G05
2026-12-03 20:40:15 UTC  CROP  X02 X02_c01.jpg scan_box=386,192,624,254 size=700x182 on=G01
2026-12-03 20:40:52 UTC  APPLY  places=9 changed=6 page_sha256=fe4c34c350db3a751763b86bb826f935bb88ef9f8f45caa1cfe614a5641756d8 answers_sha256=e586404eaa86ee5f78c15fda3c026661002d7fc1828bb81123f5095e66d4578c unknown_commands=0
2026-12-03 20:40:52 UTC  DONE  all conditions hold
2026-12-03 20:44:56 UTC  DONE  all conditions hold
2026-12-03 20:45:03 UTC  DONE  all conditions hold
```
