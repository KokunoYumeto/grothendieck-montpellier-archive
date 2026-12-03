# How the run worked: Q156x8_01_156-8_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_01_156-8_008

Page: cote 156-8, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 12:17:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:11:25 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=22
2026-12-03 12:12:02 UTC  CROP  P01 P01_c01.jpg scan_box=1335,15,1591,93 size=700x213
2026-12-03 12:12:03 UTC  CROP  P03 P03_c01.jpg scan_box=542,262,979,361 size=700x159
2026-12-03 12:12:03 UTC  CROP  P04 P04_c01.jpg scan_box=631,366,1054,457 size=700x151
2026-12-03 12:12:03 UTC  CROP  P05 P05_c01.jpg scan_box=1109,361,1589,451 size=700x131
2026-12-03 12:12:03 UTC  CROP  P06 P06_c01.jpg scan_box=360,461,813,555 size=700x145
2026-12-03 12:12:03 UTC  CROP  P07 P07_c01.jpg scan_box=1087,450,1567,552 size=700x149
2026-12-03 12:12:03 UTC  CROP  P08 P08_c01.jpg scan_box=339,543,689,641 size=700x196
2026-12-03 12:12:04 UTC  CROP  P09 P09_c01.jpg scan_box=762,837,968,910 size=700x248
2026-12-03 12:12:04 UTC  CROP  P10 P10_c01.jpg scan_box=1016,837,1185,918 size=700x336
2026-12-03 12:12:04 UTC  CROP  P12 P12_c01.jpg scan_box=1514,942,1659,1025 size=700x401
2026-12-03 12:12:04 UTC  CROP  P13 P13_c01.jpg scan_box=763,1113,1266,1180 size=700x93
2026-12-03 12:12:04 UTC  CROP  P15 P15_c01.jpg scan_box=547,1366,800,1430 size=700x177
2026-12-03 12:12:04 UTC  CROP  P15 P15_c02.jpg scan_box=892,1312,1621,1432 size=700x115
2026-12-03 12:12:04 UTC  CROP  P16 P16_c01.jpg scan_box=466,1423,536,1487 size=700x640
2026-12-03 12:12:05 UTC  CROP  P17 P17_c01.jpg scan_box=1370,1462,1448,1532 size=700x628
2026-12-03 12:12:05 UTC  CROP  P18 P18_c01.jpg scan_box=420,1614,1086,1712 size=700x103
2026-12-03 12:12:05 UTC  CROP  P20 P20_c01.jpg scan_box=1220,1727,1385,1819 size=700x390
2026-12-03 12:12:05 UTC  CROP  P21 P21_c01.jpg scan_box=382,1963,689,2075 size=700x255
2026-12-03 12:12:05 UTC  CROP  P21 P21_c02.jpg scan_box=722,1947,1308,2066 size=700x142
2026-12-03 12:12:05 UTC  CROP  P21 P21_c03.jpg scan_box=1279,1959,1615,2068 size=700x227
2026-12-03 12:12:05 UTC  CROP  P22 P22_c01.jpg scan_box=732,2194,1260,2315 size=700x160
2026-12-03 12:12:06 UTC  CROP  P22 P22_c02.jpg scan_box=1262,2192,1621,2327 size=700x263
2026-12-03 12:12:06 UTC  CROP  P24 P24_c01.jpg scan_box=23,1703,245,2028 size=478x700 on=G04
2026-12-03 12:13:36 UTC  CROP  P24 P24_c02.jpg scan_box=167,1762,255,1868 size=581x700 on=G04
2026-12-03 12:14:11 UTC  READINGS  places=19 letters=36 seen_sha256=3fbfc3eb2f2b22ef78676daafc886390fa5a54a0908256bd6c32a8b8c554c090
2026-12-03 12:17:22 UTC  APPLY  places=19 changed=12 page_sha256=097ea0c12aa4395638fe27c797a46b0e6af5496471d92fe9d4136539a968a908 answers_sha256=fce843c8344ed4ba22da187c3cabdf1b26c36aefb38c5f038b6c5280b00ba03b unknown_commands=0
2026-12-03 12:17:22 UTC  DONE  all conditions hold
```
