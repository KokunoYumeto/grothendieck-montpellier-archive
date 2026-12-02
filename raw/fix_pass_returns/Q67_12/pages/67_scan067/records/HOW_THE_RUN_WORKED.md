# How the run worked: Q67_12_67_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_12_67_067

Page: cote 67, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 12:49:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:21:05 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=21
2026-12-02 12:21:44 UTC  CROP  P01 P01_c01.jpg scan_box=272,317,424,453 size=700x626
2026-12-02 12:21:44 UTC  CROP  P03 P03_c01.jpg scan_box=1005,285,1214,391 size=700x355
2026-12-02 12:21:44 UTC  CROP  P06 P06_c01.jpg scan_box=602,686,825,843 size=700x493
2026-12-02 12:21:44 UTC  CROP  P06 P06_c02.jpg scan_box=919,675,1159,835 size=700x467
2026-12-02 12:21:45 UTC  CROP  P07 P07_c01.jpg scan_box=399,807,659,902 size=700x256
2026-12-02 12:21:45 UTC  CROP  P08 P08_c01.jpg scan_box=988,887,1381,1019 size=700x235
2026-12-02 12:21:45 UTC  CROP  P09 P09_c01.jpg scan_box=927,991,1507,1114 size=700x148
2026-12-02 12:21:46 UTC  CROP  P10 P10_c01.jpg scan_box=701,1162,805,1241 size=700x532
2026-12-02 12:21:46 UTC  CROP  P11 P11_c01.jpg scan_box=453,1434,523,1514 size=612x700
2026-12-02 12:21:46 UTC  CROP  P12 P12_c01.jpg scan_box=435,1361,764,1448 size=700x185
2026-12-02 12:21:46 UTC  CROP  P13 P13_c01.jpg scan_box=1308,1358,1515,1438 size=700x271
2026-12-02 12:21:47 UTC  CROP  P14 P14_c01.jpg scan_box=577,1531,958,1632 size=700x186
2026-12-02 12:21:47 UTC  CROP  P15 P15_c01.jpg scan_box=267,1660,1034,1820 size=700x146
2026-12-02 12:21:47 UTC  CROP  P18 P18_c01.jpg scan_box=1303,1874,1627,1972 size=700x212
2026-12-02 12:21:47 UTC  CROP  P19 P19_c01.jpg scan_box=898,2128,1236,2233 size=700x217
2026-12-02 12:21:48 UTC  CROP  P20 P20_c01.jpg scan_box=277,2253,621,2324 size=700x144
2026-12-02 12:21:48 UTC  CROP  P21 P21_c01.jpg scan_box=1360,2194,1610,2263 size=700x193
2026-12-02 12:22:50 UTC  CROP  P15 P15_c02.jpg scan_box=268,1726,523,1807 size=700x222
2026-12-02 12:22:50 UTC  CROP  P06 P06_c03.jpg scan_box=949,748,1147,842 size=700x332
2026-12-02 12:23:20 UTC  READINGS  places=17 letters=33 seen_sha256=65e9eadd7d076006b873b84a616d1cc75d6afa7989f892216f5d90f98f602be5
2026-12-02 12:25:44 UTC  APPLY  places=17 changed=7 page_sha256=789dbc1c84c747ffce0468dc66bdc77ce6302e09e67825fc169c8f951a050fcf answers_sha256=0a81f9ac7d7273b6863be72078b9d91fb88b79c3b92d439cf1eea87495a29b78 unknown_commands=0
2026-12-02 12:25:44 UTC  DONE  all conditions hold
2026-12-02 12:49:18 UTC  DONE  all conditions hold
```
