# How the run worked: Q157x3_65_157-3_322

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_65_157-3_322

Page: cote 157-3, scan 322. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:07:54 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=15
2026-12-03 20:08:13 UTC  CROP  P04 P04_c01.jpg scan_box=589,786,938,901 size=700x231
2026-12-03 20:08:13 UTC  CROP  P06 P06_c01.jpg scan_box=723,973,945,1086 size=700x356
2026-12-03 20:08:13 UTC  CROP  P08 P08_c01.jpg scan_box=1327,1062,1538,1189 size=700x421
2026-12-03 20:08:13 UTC  CROP  P09 P09_c01.jpg scan_box=1338,1172,1652,1263 size=700x203
2026-12-03 20:08:13 UTC  CROP  P09 P09_c02.jpg scan_box=330,1327,532,1414 size=700x301
2026-12-03 20:08:14 UTC  CROP  P10 P10_c01.jpg scan_box=1243,1250,1502,1373 size=700x332
2026-12-03 20:08:14 UTC  CROP  P14 P14_c01.jpg scan_box=283,1989,723,2204 size=700x342
2026-12-03 20:08:14 UTC  CROP  P15 P15_c01.jpg scan_box=304,2239,863,2338 size=700x124
2026-12-03 20:08:14 UTC  CROP  P16 P16_c01.jpg scan_box=16,23,352,644 size=379x700 on=page.jpg
2026-12-03 20:08:14 UTC  CROP  P16 P16_c02.jpg scan_box=16,527,332,1004 size=464x700 on=page.jpg
2026-12-03 20:08:14 UTC  CROP  P17 P17_c01.jpg scan_box=4,955,453,1495 size=582x700 on=page.jpg
2026-12-03 20:08:14 UTC  CROP  P17 P17_c02.jpg scan_box=4,1267,425,1843 size=512x700 on=page.jpg
2026-12-03 20:08:45 UTC  READINGS  places=9 letters=9 seen_sha256=957026b8f5b052bf22032eb2de4ae7ae744d4e55b7153d36c96db903fbb42dfb
2026-12-03 20:09:00 UTC  CROP  X01 X01_c01.jpg scan_box=284,183,1686,452 size=700x134 on=page.jpg
2026-12-03 20:09:00 UTC  CROP  X02 X02_c01.jpg scan_box=436,1447,781,1811 size=663x700 on=page.jpg
2026-12-03 20:09:07 UTC  CROP  P03 P03_c01.jpg scan_box=1473,226,1608,351 size=700x648
2026-12-03 20:09:07 UTC  CROP  P11 P11_c01.jpg scan_box=544,1479,909,1799 size=700x614 on=page.jpg
2026-12-03 20:10:26 UTC  APPLY  places=9 changed=7 page_sha256=8f8bb96363e8aa5259e687e017cc7eb1f081e224f176dd4bf13bbd9c50ddbd16 answers_sha256=29d7149412ba6511032a47e8253362bb026119a11416a74f2c0bef878de0d5e7 unknown_commands=0
2026-12-03 20:10:26 UTC  DONE  all conditions hold
2026-12-03 20:14:58 UTC  DONE  all conditions hold
```
