# How the run worked: Q156x8_25_156-8_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_25_156-8_127

Page: cote 156-8, scan 127. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:11 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=21
2026-12-03 15:30:12 UTC  CROP  P01 P01_c01.jpg scan_box=292,83,399,165 size=700x536
2026-12-03 15:30:12 UTC  CROP  P05 P05_c01.jpg scan_box=1419,219,1671,335 size=700x322 on=page.jpg
2026-12-03 15:30:13 UTC  CROP  P06 P06_c01.jpg scan_box=659,357,802,423 size=700x323
2026-12-03 15:30:13 UTC  CROP  P07 P07_c01.jpg scan_box=898,404,1326,493 size=700x146
2026-12-03 15:30:14 UTC  CROP  P08 P08_c01.jpg scan_box=1334,414,1465,491 size=700x411
2026-12-03 15:30:14 UTC  CROP  P09 P09_c01.jpg scan_box=321,602,548,731 size=700x398
2026-12-03 15:30:14 UTC  CROP  P09 P09_c02.jpg scan_box=701,623,994,714 size=700x217
2026-12-03 15:30:15 UTC  CROP  P10 P10_c01.jpg scan_box=1008,805,1233,935 size=700x404
2026-12-03 15:30:15 UTC  CROP  P11 P11_c01.jpg scan_box=630,1032,984,1148 size=700x229
2026-12-03 15:30:15 UTC  CROP  P11 P11_c02.jpg scan_box=628,1162,792,1262 size=700x427
2026-12-03 15:30:15 UTC  CROP  P13 P13_c01.jpg scan_box=607,1502,1239,1694 size=700x213
2026-12-03 15:30:16 UTC  CROP  P15 P15_c01.jpg scan_box=786,1795,897,1884 size=700x561
2026-12-03 15:30:16 UTC  CROP  P17 P17_c01.jpg scan_box=1461,1802,1562,1887 size=700x589
2026-12-03 15:30:16 UTC  CROP  P18 P18_c01.jpg scan_box=866,1973,1168,2053 size=700x185
2026-12-03 15:30:16 UTC  CROP  P19 P19_c01.jpg scan_box=996,2068,1184,2179 size=700x413
2026-12-03 15:30:17 UTC  CROP  P20 P20_c01.jpg scan_box=378,2186,876,2284 size=700x138
2026-12-03 15:30:17 UTC  CROP  P21 P21_c01.jpg scan_box=715,2246,1106,2339 size=700x166
2026-12-03 15:30:17 UTC  CROP  P22 P22_c01.jpg scan_box=1414,2236,1621,2338 size=700x345 on=G05
2026-12-03 15:30:18 UTC  CROP  P23 P23_c01.jpg scan_box=33,887,394,1205 size=700x617
2026-12-03 15:31:37 UTC  READINGS  places=17 letters=30 seen_sha256=5d0347c1a71ef777cdee6ed792fe13393f846a3a354e2315dfa142a12d69a616
2026-12-03 15:33:11 UTC  CROP  P10 P10_c02.jpg scan_box=666,805,764,889 size=700x600
2026-12-03 15:33:12 UTC  CROP  P22 P22_c02.jpg scan_box=223,804,450,1047 size=654x700 on=M01
2026-12-03 15:33:12 UTC  CROP  X01 X01_c01.jpg scan_box=1274,1890,1450,1980 size=700x358 on=G05
2026-12-03 15:36:07 UTC  APPLY  places=17 changed=15 page_sha256=a3a90996ca248ed5f21c8fe02ae5feaa94d58677e847c8d9f5d83f8e6a2ad97f answers_sha256=459b1ee114d03e024beeca9ddeedd8026a23468a3302b4f5009fba865696573a unknown_commands=0
2026-12-03 15:36:07 UTC  DONE  all conditions hold
2026-12-03 15:45:10 UTC  DONE  all conditions hold
```
