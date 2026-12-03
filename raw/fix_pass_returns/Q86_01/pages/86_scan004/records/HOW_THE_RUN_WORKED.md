# How the run worked: Q86_01_86_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_01_86_004

Page: cote 86, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 08:41:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:36:40 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=23
2026-12-03 08:37:44 UTC  CROP  P01 P01_c01.jpg scan_box=272,57,784,131 size=700x101
2026-12-03 08:37:45 UTC  CROP  P02 P02_c01.jpg scan_box=955,63,1145,130 size=700x247
2026-12-03 08:37:45 UTC  CROP  P03 P03_c01.jpg scan_box=1265,53,1548,131 size=700x193
2026-12-03 08:37:45 UTC  CROP  P05 P05_c01.jpg scan_box=1426,261,1664,343 size=700x241
2026-12-03 08:37:45 UTC  CROP  P07 P07_c01.jpg scan_box=1058,474,1351,580 size=700x253
2026-12-03 08:37:45 UTC  CROP  P08 P08_c01.jpg scan_box=327,598,572,670 size=700x206
2026-12-03 08:37:45 UTC  CROP  P09 P09_c01.jpg scan_box=1100,598,1307,667 size=700x233
2026-12-03 08:37:45 UTC  CROP  P10 P10_c01.jpg scan_box=328,730,658,818 size=700x187
2026-12-03 08:37:46 UTC  CROP  P11 P11_c01.jpg scan_box=1297,738,1646,808 size=700x140
2026-12-03 08:37:46 UTC  CROP  P12 P12_c01.jpg scan_box=1164,786,1638,880 size=700x139
2026-12-03 08:37:46 UTC  CROP  P13 P13_c01.jpg scan_box=347,935,629,1068 size=700x330
2026-12-03 08:37:46 UTC  CROP  P13 P13_c02.jpg scan_box=814,927,1223,1060 size=700x228
2026-12-03 08:37:46 UTC  CROP  P13 P13_c03.jpg scan_box=1263,870,1466,1012 size=700x490
2026-12-03 08:37:46 UTC  CROP  P15 P15_c01.jpg scan_box=290,1435,510,1505 size=700x223
2026-12-03 08:37:46 UTC  CROP  P20 P20_c01.jpg scan_box=1351,1614,1661,1706 size=700x208
2026-12-03 08:37:47 UTC  CROP  P22 P22_c01.jpg scan_box=285,1794,702,1913 size=700x200
2026-12-03 08:37:47 UTC  CROP  P23 P23_c01.jpg scan_box=898,1805,993,1887 size=700x604
2026-12-03 08:37:47 UTC  CROP  P25 P25_c01.jpg scan_box=203,1994,1314,2354 size=700x227
2026-12-03 08:37:47 UTC  CROP  X01 X01_c01.jpg scan_box=277,152,506,224 size=700x220 on=G02
2026-12-03 08:38:21 UTC  CROP  P25 P25_c02.jpg scan_box=11,1500,372,2087 size=430x700
2026-12-03 08:38:21 UTC  CROP  P25 P25_c03.jpg scan_box=974,1982,1662,2350 size=700x374
2026-12-03 08:38:21 UTC  CROP  P11 P11_c02.jpg scan_box=809,261,1164,345 size=700x166 on=G02
2026-12-03 08:38:51 UTC  READINGS  places=19 letters=38 seen_sha256=f3f1cd62d7e6d11f5375e419b077ee0bd3f1e773f4dadc5871789fb5bbc03adf
2026-12-03 08:41:02 UTC  APPLY  places=19 changed=3 page_sha256=15fa4d5895adf2ebff6604c55250fc1b9303e4921dc93cf6209034d29d6a4294 answers_sha256=076fd71c8c9cec0b7c95e8c57a034ea6320c583988f2879bc012de082db01c37 unknown_commands=0
2026-12-03 08:41:02 UTC  DONE  all conditions hold
```
