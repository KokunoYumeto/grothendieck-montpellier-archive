# How the run worked: N34_01_34_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_01_34_024

Page: cote 34, scan 24. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:01:54 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=14
2026-12-01 18:03:01 UTC  CROP  P02 P02_c01.jpg scan_box=1149,64,1536,146 size=700x148
2026-12-01 18:03:02 UTC  CROP  P03 P03_c01.jpg scan_box=254,134,507,207 size=700x202
2026-12-01 18:03:02 UTC  CROP  P05 P05_c01.jpg scan_box=1316,192,1652,269 size=700x160
2026-12-01 18:03:02 UTC  CROP  P07 P07_c01.jpg scan_box=706,356,940,423 size=700x200
2026-12-01 18:03:02 UTC  CROP  P11 P11_c01.jpg scan_box=599,731,746,803 size=700x343
2026-12-01 18:03:03 UTC  CROP  P11 P11_c02.jpg scan_box=1076,681,1435,777 size=700x187
2026-12-01 18:03:03 UTC  CROP  P13 P13_c01.jpg scan_box=1429,1394,1601,1466 size=700x293
2026-12-01 18:03:03 UTC  CROP  P14 P14_c01.jpg scan_box=426,1523,508,1595 size=700x615
2026-12-01 18:03:03 UTC  CROP  P16 P16_c01.jpg scan_box=321,1783,454,1851 size=700x358
2026-12-01 18:03:04 UTC  CROP  P18 P18_c01.jpg scan_box=315,1836,629,1937 size=700x225
2026-12-01 18:03:04 UTC  CROP  P19 P19_c01.jpg scan_box=989,1815,1323,1906 size=700x191
2026-12-01 18:03:04 UTC  CROP  P20 P20_c01.jpg scan_box=347,1930,448,1993 size=700x437
2026-12-01 18:03:05 UTC  CROP  P22 P22_c01.jpg scan_box=355,2045,464,2115 size=700x450
2026-12-01 18:03:05 UTC  CROP  P23 P23_c01.jpg scan_box=711,2003,914,2075 size=700x248
2026-12-01 18:03:05 UTC  CROP  P22 P22_c02.jpg scan_box=1447,2012,1607,2097 size=700x372
2026-12-01 18:03:43 UTC  READINGS  places=13 letters=26 seen_sha256=0242f83caa31edaca0815536b35c7580e0ddaeddd236356336ef337ecf0bce4c
2026-12-01 18:04:49 UTC  CROP  P19 P19_c02.jpg scan_box=1279,1803,1636,1889 size=700x169
2026-12-01 18:05:58 UTC  APPLY  places=13 changed=3 page_sha256=8c223b209b7ca5416be99d75dfd433546cc7a77afc24149a8bfd2eced58daa8f answers_sha256=947b038c8bc14e243e8c3c2bf571770efef0f39cb582904cfda82749e197c226 unknown_commands=0
2026-12-01 18:05:58 UTC  DONE  all conditions hold
2026-12-01 18:08:03 UTC  DONE  all conditions hold
```
