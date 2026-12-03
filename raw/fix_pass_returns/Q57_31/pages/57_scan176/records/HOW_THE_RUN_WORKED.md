# How the run worked: Q57_31_57_176

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_31_57_176

Page: cote 57, scan 176. Written by tools/done.py from out/progress.log, 2026-12-03 15:19:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:11:53 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=23
2026-12-03 15:12:55 UTC  CROP  P01 P01_c01.jpg scan_box=391,110,494,160 size=700x340
2026-12-03 15:12:55 UTC  CROP  P02 P02_c01.jpg scan_box=606,84,900,186 size=700x243
2026-12-03 15:12:56 UTC  CROP  P02 P02_c02.jpg scan_box=1110,91,1536,198 size=700x176
2026-12-03 15:12:56 UTC  CROP  P04 P04_c01.jpg scan_box=467,340,695,429 size=700x273
2026-12-03 15:12:56 UTC  CROP  P05 P05_c01.jpg scan_box=432,449,536,521 size=700x485
2026-12-03 15:12:57 UTC  CROP  P07 P07_c01.jpg scan_box=1063,558,1149,618 size=700x488
2026-12-03 15:12:57 UTC  CROP  P08 P08_c01.jpg scan_box=1185,617,1655,766 size=700x222
2026-12-03 15:12:57 UTC  CROP  P10 P10_c01.jpg scan_box=348,922,464,999 size=700x465
2026-12-03 15:12:57 UTC  CROP  P11 P11_c01.jpg scan_box=613,869,908,958 size=700x211
2026-12-03 15:12:58 UTC  CROP  P13 P13_c01.jpg scan_box=376,997,660,1095 size=700x242
2026-12-03 15:12:58 UTC  CROP  P14 P14_c01.jpg scan_box=655,1146,723,1201 size=700x566
2026-12-03 15:12:58 UTC  CROP  P15 P15_c01.jpg scan_box=869,1181,1187,1254 size=700x161
2026-12-03 15:12:59 UTC  CROP  P18 P18_c01.jpg scan_box=1179,1756,1267,1850 size=655x700
2026-12-03 15:12:59 UTC  CROP  P19 P19_c01.jpg scan_box=1267,1739,1503,1854 size=700x341
2026-12-03 15:12:59 UTC  CROP  P19 P19_c02.jpg scan_box=1453,1749,1603,1829 size=700x373
2026-12-03 15:12:59 UTC  CROP  P20 P20_c01.jpg scan_box=1384,1820,1653,1897 size=700x200
2026-12-03 15:13:00 UTC  CROP  P22 P22_c01.jpg scan_box=1418,1952,1661,2035 size=700x239
2026-12-03 15:13:00 UTC  CROP  P23 P23_c01.jpg scan_box=1183,2063,1406,2125 size=700x195
2026-12-03 15:13:00 UTC  CROP  P24 P24_c01.jpg scan_box=1449,2024,1663,2127 size=700x337 on=page.jpg
2026-12-03 15:14:26 UTC  READINGS  places=18 letters=36 seen_sha256=a988501335c68de06429508c32e53a136ba26763abb34af85c4f0f395cc825c3
2026-12-03 15:16:23 UTC  CROP  P24 P24_c02.jpg scan_box=1264,611,1652,699 size=700x159 on=G02
2026-12-03 15:16:23 UTC  CROP  X01 X01_c01.jpg scan_box=1366,1811,1661,1940 size=700x306 on=G05
2026-12-03 15:18:22 UTC  CROP  X02 X02_c01.jpg scan_box=1382,1827,1658,1909 size=700x208 on=G05
2026-12-03 15:18:22 UTC  CROP  X03 X03_c01.jpg scan_box=1313,1817,1656,1938 size=700x247 on=G05
2026-12-03 15:18:22 UTC  CROP  X04 X04_c01.jpg scan_box=381,1521,683,1651 size=700x301 on=page.jpg
2026-12-03 15:19:45 UTC  APPLY  places=18 changed=10 page_sha256=d5a0bd1b348782b7372e00cc1f85323d39b08e692a8e68e3e330da2a439a01ff answers_sha256=89dfacc3f2ef4eba25bb410f1f9d37daad6184f03254feadb4b31cd35354443f unknown_commands=0
2026-12-03 15:19:45 UTC  DONE  all conditions hold
```
