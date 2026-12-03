# How the run worked: Q156x6_07_156-6_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_07_156-6_068

Page: cote 156-6, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 12:30:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 15 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 12 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 3 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: P24 (none (G03 x0.83)), P26 (none (G03 x0.83)), P27 (none (G03 x0.83)).

## The log

```
2026-12-03 12:14:07 UTC  PLACES  places=25 pictures=5 his=4 placed_by_map=41
2026-12-03 12:16:01 UTC  CROP  P04 P04_c01.jpg scan_box=1179,83,1468,164 size=700x196
2026-12-03 12:16:01 UTC  CROP  P08 P08_c01.jpg scan_box=607,276,917,392 size=700x262
2026-12-03 12:16:01 UTC  CROP  P08 P08_c02.jpg scan_box=997,281,1359,394 size=700x219
2026-12-03 12:16:01 UTC  CROP  P10 P10_c01.jpg scan_box=1120,364,1391,457 size=700x240
2026-12-03 12:16:02 UTC  CROP  P12 P12_c01.jpg scan_box=907,451,1127,548 size=700x309
2026-12-03 12:16:02 UTC  CROP  P14 P14_c01.jpg scan_box=1437,413,1638,561 size=700x515
2026-12-03 12:16:02 UTC  CROP  P16 P16_c01.jpg scan_box=512,561,686,635 size=700x298
2026-12-03 12:16:02 UTC  CROP  P19 P19_c01.jpg scan_box=491,644,850,754 size=700x214
2026-12-03 12:16:02 UTC  CROP  P20 P20_c01.jpg scan_box=907,638,1069,729 size=700x393
2026-12-03 12:16:02 UTC  CROP  P21 P21_c01.jpg scan_box=225,1028,428,1153 size=700x431
2026-12-03 12:16:03 UTC  CROP  P22 P22_c01.jpg scan_box=737,1118,990,1221 size=700x285
2026-12-03 12:16:03 UTC  CROP  P28 P28_c01.jpg scan_box=254,1800,492,1929 size=700x379
2026-12-03 12:16:03 UTC  CROP  P29 P29_c01.jpg scan_box=1037,1734,1527,1848 size=700x163
2026-12-03 12:16:03 UTC  CROP  P30 P30_c01.jpg scan_box=931,1867,1125,1971 size=700x375
2026-12-03 12:16:03 UTC  CROP  P31 P31_c01.jpg scan_box=1434,1855,1520,1949 size=640x700
2026-12-03 12:16:03 UTC  CROP  P33 P33_c01.jpg scan_box=777,1977,1035,2096 size=700x323
2026-12-03 12:16:04 UTC  CROP  P34 P34_c01.jpg scan_box=1029,1965,1146,2075 size=700x658
2026-12-03 12:16:04 UTC  CROP  P35 P35_c01.jpg scan_box=754,2078,1047,2157 size=700x189
2026-12-03 12:16:04 UTC  CROP  P37 P37_c01.jpg scan_box=276,2137,715,2258 size=700x193
2026-12-03 12:16:04 UTC  CROP  P37 P37_c02.jpg scan_box=708,2144,934,2227 size=700x257
2026-12-03 12:16:04 UTC  CROP  P38 P38_c01.jpg scan_box=627,2224,929,2318 size=700x218
2026-12-03 12:16:04 UTC  CROP  P38 P38_c02.jpg scan_box=955,2206,1284,2321 size=700x245
2026-12-03 12:16:05 UTC  CROP  P42 P42_c01.jpg scan_box=0,678,463,1205 size=615x700 on=page.jpg
2026-12-03 12:16:05 UTC  CROP  P42 P42_c02.jpg scan_box=7,1119,351,1476 size=675x700 on=M01
2026-12-03 12:18:07 UTC  READINGS  places=25 letters=43 seen_sha256=567bb97f248aae950b878dccd290a5f86eb44635da2abd6dc42c1288bab1a420
2026-12-03 12:26:10 UTC  APPLY  places=25 changed=17 page_sha256=e08548c6f0fbf2fede404967db2c1bfb7f6c3bd33ddaa638439261b18ba059fa answers_sha256=bfb174ad33a42b9e74afd86dd46f0ff3a509d01c09cec7994b74aec0cfed3b0b unknown_commands=0
2026-12-03 12:26:10 UTC  DONE  all conditions hold
2026-12-03 12:30:25 UTC  DONE  all conditions hold
```
