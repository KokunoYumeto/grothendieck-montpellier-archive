# How the run worked: Q57_29_57_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_29_57_166

Page: cote 57, scan 166. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 15 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 7 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 25 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:03:51 UTC  PLACES  places=33 pictures=4 his=0 placed_by_map=39
2026-12-03 15:05:20 UTC  CROP  P04 P04_c01.jpg scan_box=1161,167,1310,241 size=700x348
2026-12-03 15:05:20 UTC  CROP  P05 P05_c01.jpg scan_box=1502,181,1667,258 size=700x327 on=page.jpg
2026-12-03 15:05:20 UTC  CROP  P06 P06_c01.jpg scan_box=243,222,600,293 size=700x139
2026-12-03 15:05:20 UTC  CROP  P09 P09_c01.jpg scan_box=529,384,643,457 size=700x448
2026-12-03 15:05:20 UTC  CROP  P10 P10_c01.jpg scan_box=647,379,818,463 size=700x344
2026-12-03 15:05:20 UTC  CROP  P11 P11_c01.jpg scan_box=748,380,916,456 size=700x317
2026-12-03 15:05:21 UTC  CROP  P12 P12_c01.jpg scan_box=825,370,925,443 size=700x511
2026-12-03 15:05:21 UTC  CROP  P13 P13_c01.jpg scan_box=885,395,1360,463 size=700x100
2026-12-03 15:05:21 UTC  CROP  P14 P14_c01.jpg scan_box=1358,390,1603,458 size=700x194
2026-12-03 15:05:21 UTC  CROP  P15 P15_c01.jpg scan_box=98,520,323,585 size=700x202
2026-12-03 15:05:21 UTC  CROP  P18 P18_c01.jpg scan_box=1237,528,1453,591 size=700x204
2026-12-03 15:05:22 UTC  CROP  P22 P22_c01.jpg scan_box=218,655,423,719 size=700x219
2026-12-03 15:05:22 UTC  CROP  P23 P23_c01.jpg scan_box=968,624,1591,720 size=700x108
2026-12-03 15:05:22 UTC  CROP  P25 P25_c01.jpg scan_box=818,692,984,755 size=700x266
2026-12-03 15:05:22 UTC  CROP  P27 P27_c01.jpg scan_box=583,752,654,840 size=565x700
2026-12-03 15:05:23 UTC  CROP  P28 P28_c01.jpg scan_box=581,762,719,842 size=700x406
2026-12-03 15:05:23 UTC  CROP  P29 P29_c01.jpg scan_box=933,745,1074,830 size=700x422
2026-12-03 15:05:23 UTC  CROP  P30 P30_c01.jpg scan_box=680,824,824,884 size=700x292
2026-12-03 15:05:23 UTC  CROP  P31 P31_c01.jpg scan_box=122,907,339,983 size=700x245
2026-12-03 15:05:23 UTC  CROP  P32 P32_c01.jpg scan_box=528,898,722,968 size=700x253
2026-12-03 15:05:23 UTC  CROP  P33 P33_c01.jpg scan_box=1070,880,1367,953 size=700x172
2026-12-03 15:05:24 UTC  CROP  P34 P34_c01.jpg scan_box=638,959,841,1027 size=700x234
2026-12-03 15:05:24 UTC  CROP  P35 P35_c01.jpg scan_box=1480,929,1645,1006 size=700x327
2026-12-03 15:05:24 UTC  CROP  P36 P36_c01.jpg scan_box=831,1000,1093,1073 size=700x195
2026-12-03 15:05:24 UTC  CROP  P37 P37_c01.jpg scan_box=198,1080,694,1157 size=700x109
2026-12-03 15:05:24 UTC  CROP  P38 P38_c01.jpg scan_box=1056,1041,1341,1129 size=700x216
2026-12-03 15:05:25 UTC  CROP  P39 P39_c01.jpg scan_box=213,1128,749,1181 size=700x69
2026-12-03 15:05:25 UTC  CROP  P40 P40_c01.jpg scan_box=20,253,231,486 size=634x700 on=G01
2026-12-03 15:05:25 UTC  CROP  P41 P41_c01.jpg scan_box=16,405,125,832 size=179x700 on=G02
2026-12-03 15:07:34 UTC  READINGS  places=33 letters=62 seen_sha256=a68b4bb80c96935ab707f088bf5f1356d0cbd4d2e36327e6082bff10af4abd96
2026-12-03 15:12:22 UTC  CROP  P03 P03_c01.jpg scan_box=327,158,672,243 size=700x172
2026-12-03 15:12:22 UTC  CROP  P08 P08_c01.jpg scan_box=1114,342,1489,404 size=700x116
2026-12-03 15:12:22 UTC  CROP  X01 X01_c01.jpg scan_box=1243,629,1426,687 size=700x222 on=G02
2026-12-03 15:12:22 UTC  CROP  X02 X02_c01.jpg scan_box=600,327,1094,399 size=700x102 on=G01
2026-12-03 15:12:23 UTC  CROP  X03 X03_c01.jpg scan_box=231,334,584,402 size=700x135 on=G01
2026-12-03 15:12:23 UTC  CROP  X04 X04_c01.jpg scan_box=1474,807,1662,907 size=700x372 on=page.jpg
2026-12-03 15:15:33 UTC  APPLY  places=33 changed=21 page_sha256=be102eb51c172bee74d7b657dfff2dc2738c25c86492bfb49724d5f965cec336 answers_sha256=65992e59bee0569df1e84641f5d184fa9a6200d510d5aac805c42b9bba4df03d unknown_commands=0
2026-12-03 15:15:33 UTC  DONE  all conditions hold
2026-12-03 15:28:21 UTC  DONE  all conditions hold
```
