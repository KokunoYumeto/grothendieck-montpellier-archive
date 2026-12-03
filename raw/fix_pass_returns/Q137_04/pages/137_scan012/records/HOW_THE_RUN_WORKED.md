# How the run worked: Q137_04_137_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_04_137_012

Page: cote 137, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 14:08:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: X01 (none (G03 x1.00)).

## The log

```
2026-12-03 14:02:37 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=26
2026-12-03 14:03:39 UTC  CROP  P03 P03_c01.jpg scan_box=1075,189,1192,259 size=700x419
2026-12-03 14:03:39 UTC  CROP  P07 P07_c01.jpg scan_box=582,614,728,706 size=700x441
2026-12-03 14:03:40 UTC  CROP  P09 P09_c01.jpg scan_box=777,911,858,976 size=700x562
2026-12-03 14:03:40 UTC  CROP  P09 P09_c02.jpg scan_box=1173,902,1241,974 size=661x700
2026-12-03 14:03:41 UTC  CROP  P10 P10_c01.jpg scan_box=247,968,351,1025 size=700x384
2026-12-03 14:03:41 UTC  CROP  P11 P11_c01.jpg scan_box=673,989,751,1045 size=700x503
2026-12-03 14:03:42 UTC  CROP  P13 P13_c01.jpg scan_box=804,1049,897,1101 size=700x391
2026-12-03 14:03:42 UTC  CROP  P14 P14_c01.jpg scan_box=1045,1039,1262,1122 size=700x268
2026-12-03 14:03:43 UTC  CROP  P15 P15_c01.jpg scan_box=1262,996,1427,1100 size=700x441
2026-12-03 14:03:43 UTC  CROP  P16 P16_c01.jpg scan_box=1206,1104,1450,1173 size=700x198 on=G02
2026-12-03 14:03:44 UTC  CROP  P17 P17_c01.jpg scan_box=488,1179,831,1259 size=700x163
2026-12-03 14:03:44 UTC  CROP  P18 P18_c01.jpg scan_box=326,1257,606,1340 size=700x208 on=G03
2026-12-03 14:03:45 UTC  CROP  P20 P20_c01.jpg scan_box=454,1390,768,1520 size=700x290 on=page.jpg
2026-12-03 14:03:45 UTC  CROP  P20 P20_c02.jpg scan_box=908,1379,1355,1516 size=700x215 on=page.jpg
2026-12-03 14:03:45 UTC  CROP  P22 P22_c01.jpg scan_box=839,1564,1101,1687 size=700x329
2026-12-03 14:03:46 UTC  CROP  P22 P22_c02.jpg scan_box=576,1593,788,1686 size=700x307
2026-12-03 14:03:46 UTC  CROP  P23 P23_c01.jpg scan_box=862,1683,1128,1811 size=700x337
2026-12-03 14:03:47 UTC  CROP  P24 P24_c01.jpg scan_box=367,1818,813,1883 size=700x102
2026-12-03 14:03:47 UTC  CROP  P25 P25_c01.jpg scan_box=369,1950,756,2053 size=700x186
2026-12-03 14:04:27 UTC  CROP  P03 P03_c02.jpg scan_box=959,188,1082,255 size=700x381
2026-12-03 14:05:09 UTC  READINGS  places=16 letters=31 seen_sha256=06617ce66e81f6a28245efbc943f2497c502e00b2872f96440e194f69cbf11a1
2026-12-03 14:06:51 UTC  CROP  P24 P24_c02.jpg scan_box=1178,1730,1427,1792 size=700x174
2026-12-03 14:07:41 UTC  CROP  X02 X02_c01.jpg scan_box=953,1833,1027,1871 size=700x359 on=G04
2026-12-03 14:08:51 UTC  APPLY  places=16 changed=14 page_sha256=9193cc9932a8abcabcfc114c362a37c038463e32742ef018513ba7f4cf4011a0 answers_sha256=c67a010ff4956a80950b70ec317802444a9725679982ef00e0a937e97b9127db unknown_commands=0
2026-12-03 14:08:51 UTC  DONE  all conditions hold
```
