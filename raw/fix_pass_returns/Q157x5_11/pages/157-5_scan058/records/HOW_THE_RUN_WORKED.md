# How the run worked: Q157x5_11_157-5_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_11_157-5_058

Page: cote 157-5, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 16:21:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:18 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=22
2026-12-03 16:00:19 UTC  CROP  P01 P01_c01.jpg scan_box=372,105,520,178 size=700x345
2026-12-03 16:00:19 UTC  CROP  P02 P02_c01.jpg scan_box=1071,101,1288,188 size=700x281
2026-12-03 16:00:19 UTC  CROP  P03 P03_c01.jpg scan_box=569,185,1012,292 size=700x169
2026-12-03 16:00:20 UTC  CROP  P04 P04_c01.jpg scan_box=1148,275,1286,375 size=700x507
2026-12-03 16:00:20 UTC  CROP  P06 P06_c01.jpg scan_box=681,378,884,458 size=700x276
2026-12-03 16:00:20 UTC  CROP  P07 P07_c01.jpg scan_box=1024,367,1135,434 size=700x423
2026-12-03 16:00:20 UTC  CROP  P08 P08_c01.jpg scan_box=1084,450,1347,529 size=700x210
2026-12-03 16:00:21 UTC  CROP  P08 P08_c02.jpg scan_box=785,573,1334,678 size=700x134
2026-12-03 16:00:21 UTC  CROP  P09 P09_c01.jpg scan_box=1132,805,1238,882 size=700x508
2026-12-03 16:00:21 UTC  CROP  P10 P10_c01.jpg scan_box=441,941,915,1054 size=700x167
2026-12-03 16:00:21 UTC  CROP  P12 P12_c01.jpg scan_box=1080,975,1404,1088 size=700x244
2026-12-03 16:00:21 UTC  CROP  P15 P15_c01.jpg scan_box=604,1377,959,1467 size=700x177
2026-12-03 16:00:22 UTC  CROP  P21 P21_c01.jpg scan_box=838,2069,1062,2169 size=700x312
2026-12-03 16:00:22 UTC  CROP  P22 P22_c01.jpg scan_box=314,2280,377,2341 size=700x678
2026-12-03 16:02:41 UTC  CROP  P10 P10_c02.jpg scan_box=685,933,769,1039 size=555x700
2026-12-03 16:03:12 UTC  READINGS  places=13 letters=13 seen_sha256=e2730a9acd02761ac62e28af4c37c162acdd000303d692fe413dbdb2be383688
2026-12-03 16:05:01 UTC  CROP  P02 P02_c02.jpg scan_box=1077,108,1190,178 size=700x434
2026-12-03 16:06:14 UTC  CROP  X01 X01_c01.jpg scan_box=1012,2149,1518,2250 size=700x140 on=G05
2026-12-03 16:08:44 UTC  APPLY  places=13 changed=11 page_sha256=bc20358eba3f2381df52d444fa1fc2f599c8a8d127720ebfb7c5825d7a6be74c answers_sha256=cf05ab6869a2d04b42e8aa5c4e99ba8b81e0911438fc7082d2143bf0564a0b53 unknown_commands=0
2026-12-03 16:08:44 UTC  DONE  all conditions hold
2026-12-03 16:11:22 UTC  APPLY  places=13 changed=11 page_sha256=bc20358eba3f2381df52d444fa1fc2f599c8a8d127720ebfb7c5825d7a6be74c answers_sha256=0bf0d2c4d33b2cc3e6c8111505827d94bcdae2b4f31b8670d58fc5503ff0d85a unknown_commands=0
2026-12-03 16:11:22 UTC  DONE  all conditions hold
2026-12-03 16:21:22 UTC  DONE  all conditions hold
```
