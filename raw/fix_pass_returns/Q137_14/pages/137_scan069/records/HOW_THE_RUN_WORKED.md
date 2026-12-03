# How the run worked: Q137_14_137_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_14_137_069

Page: cote 137, scan 69. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-03 14:38:52 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=20
2026-12-03 14:40:44 UTC  CROP  P02 P02_c01.jpg scan_box=1000,33,1407,140 size=700x184 on=page.jpg
2026-12-03 14:40:44 UTC  CROP  P05 P05_c01.jpg scan_box=414,335,737,445 size=700x238 on=G02
2026-12-03 14:40:44 UTC  CROP  P05 P05_c02.jpg scan_box=776,321,1012,425 size=700x308 on=G02
2026-12-03 14:40:45 UTC  CROP  P05 P05_c03.jpg scan_box=1026,515,1368,653 size=700x282
2026-12-03 14:40:45 UTC  CROP  P05 P05_c04.jpg scan_box=397,535,1003,679 size=700x166
2026-12-03 14:40:45 UTC  CROP  P06 P06_c01.jpg scan_box=1072,804,1432,901 size=700x189
2026-12-03 14:40:45 UTC  CROP  P07 P07_c01.jpg scan_box=300,906,669,983 size=700x146
2026-12-03 14:40:45 UTC  CROP  P08 P08_c01.jpg scan_box=299,997,507,1075 size=700x262
2026-12-03 14:40:45 UTC  CROP  P09 P09_c01.jpg scan_box=431,1228,519,1297 size=700x549
2026-12-03 14:40:46 UTC  CROP  P10 P10_c01.jpg scan_box=603,1369,846,1447 size=700x225
2026-12-03 14:40:46 UTC  CROP  P11 P11_c01.jpg scan_box=890,1450,976,1536 size=700x700
2026-12-03 14:40:46 UTC  CROP  P12 P12_c01.jpg scan_box=1066,1448,1253,1534 size=700x322
2026-12-03 14:40:46 UTC  CROP  P13 P13_c01.jpg scan_box=627,1514,1166,1590 size=700x99
2026-12-03 14:40:46 UTC  CROP  P14 P14_c01.jpg scan_box=878,1612,1083,1686 size=700x253
2026-12-03 14:40:46 UTC  CROP  P15 P15_c01.jpg scan_box=469,1799,685,1881 size=700x266
2026-12-03 14:40:47 UTC  CROP  P16 P16_c01.jpg scan_box=300,1882,767,1952 size=700x105
2026-12-03 14:40:47 UTC  CROP  P17 P17_c01.jpg scan_box=305,1949,654,2030 size=700x162
2026-12-03 14:40:47 UTC  CROP  P17 P17_c02.jpg scan_box=620,1947,1030,2028 size=700x138
2026-12-03 14:40:47 UTC  CROP  P18 P18_c01.jpg scan_box=463,2028,1023,2104 size=700x95
2026-12-03 14:40:47 UTC  CROP  P20 P20_c01.jpg scan_box=991,2154,1435,2217 size=700x99
2026-12-03 14:40:47 UTC  CROP  P04 P04_c01.jpg scan_box=708,151,933,225 size=700x230 on=G01
2026-12-03 14:43:18 UTC  READINGS  places=19 letters=35 seen_sha256=cfe881862c3ea07c9e3cfe83bf28086c523d11c7489b4a6e0f41c88d6c0cbf62
2026-12-03 14:46:17 UTC  CROP  X02 X02_c01.jpg scan_box=680,1120,761,1199 size=700x683 on=G05
2026-12-03 14:46:18 UTC  CROP  X03 X03_c01.jpg scan_box=861,1295,929,1364 size=690x700 on=G05
2026-12-03 14:46:18 UTC  CROP  X04 X04_c01.jpg scan_box=660,2099,834,2160 size=700x245 on=G07
2026-12-03 14:49:26 UTC  APPLY  places=19 changed=16 page_sha256=eff71a592962d8adb65dcd882f8bc81d8b3361e9996932b51fd55a60ba1ce3b6 answers_sha256=bf049d5fc0f2837f62685ad6af9156059e06192f7bb4b0f333b2550f55efdc6f unknown_commands=0
2026-12-03 14:49:27 UTC  DONE-NOT-YET  1 missing
2026-12-03 14:49:37 UTC  CROP  X01 X01_c01.jpg scan_box=366,1139,619,1226 size=700x241 on=G05
2026-12-03 14:50:04 UTC  APPLY  places=19 changed=16 page_sha256=eff71a592962d8adb65dcd882f8bc81d8b3361e9996932b51fd55a60ba1ce3b6 answers_sha256=bf049d5fc0f2837f62685ad6af9156059e06192f7bb4b0f333b2550f55efdc6f unknown_commands=0
2026-12-03 14:50:04 UTC  DONE  all conditions hold
2026-12-03 14:50:50 UTC  DONE  all conditions hold
```
