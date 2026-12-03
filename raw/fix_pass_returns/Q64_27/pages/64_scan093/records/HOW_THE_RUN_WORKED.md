# How the run worked: Q64_27_64_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_27_64_093

Page: cote 64, scan 93. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:36 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=20
2026-12-03 15:25:52 UTC  CROP  P01 P01_c01.jpg scan_box=489,326,933,416 size=700x142
2026-12-03 15:25:52 UTC  CROP  P03 P03_c01.jpg scan_box=1350,393,1582,507 size=700x344
2026-12-03 15:25:52 UTC  CROP  P04 P04_c01.jpg scan_box=1316,559,1530,697 size=700x451
2026-12-03 15:25:53 UTC  CROP  P07 P07_c01.jpg scan_box=1264,684,1669,806 size=700x211
2026-12-03 15:25:54 UTC  CROP  P09 P09_c01.jpg scan_box=306,995,560,1126 size=700x361
2026-12-03 15:25:54 UTC  CROP  P10 P10_c01.jpg scan_box=1183,938,1287,1045 size=680x700
2026-12-03 15:25:54 UTC  CROP  P12 P12_c01.jpg scan_box=484,1131,563,1216 size=651x700
2026-12-03 15:25:54 UTC  CROP  P15 P15_c01.jpg scan_box=856,1456,1646,1591 size=700x120
2026-12-03 15:25:55 UTC  CROP  P18 P18_c01.jpg scan_box=263,1943,429,2070 size=700x536
2026-12-03 15:25:55 UTC  CROP  P19 P19_c01.jpg scan_box=477,2022,902,2159 size=700x226
2026-12-03 15:25:55 UTC  CROP  P19 P19_c02.jpg scan_box=710,2017,800,2115 size=643x700
2026-12-03 15:25:55 UTC  CROP  X01 X01_c01.jpg scan_box=280,1429,581,1544 size=700x267 on=G04
2026-12-03 15:25:56 UTC  CROP  X02 X02_c01.jpg scan_box=1066,2225,1370,2327 size=700x235 on=G05
2026-12-03 15:26:59 UTC  READINGS  places=10 letters=17 seen_sha256=8a9f030477afe23d6dc3f8062c166078989a8bd3a336c01717f5714ed3e28bc8
2026-12-03 15:29:22 UTC  APPLY  places=10 changed=9 page_sha256=30427fae8d19126bc1ab6d0dcd80c0de2d65a5ad7361b4c840130fa1750842da answers_sha256=ab598e1e071928f7bbca0f5f2f0e501ef68067b7c2c89b8d93e11ceb1fbe1483 unknown_commands=0
2026-12-03 15:29:22 UTC  DONE  all conditions hold
```
