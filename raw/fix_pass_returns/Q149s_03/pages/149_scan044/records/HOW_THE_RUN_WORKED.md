# How the run worked: Q149s_03_149_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_03_149_044

Page: cote 149, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 15:52:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:12 UTC  PLACES  places=2 pictures=5 his=0 placed_by_map=17
2026-12-02 15:48:56 UTC  CROP  P05 P05_c01.jpg scan_box=902,655,1239,756 size=700x210
2026-12-02 15:48:56 UTC  CROP  X01 X01_c01.jpg scan_box=720,260,1060,334 size=700x152 on=G01
2026-12-02 15:48:56 UTC  CROP  X02 X02_c01.jpg scan_box=1015,359,1346,455 size=700x203 on=G01
2026-12-02 15:48:57 UTC  CROP  X03 X03_c01.jpg scan_box=1214,1125,1549,1215 size=700x188 on=G03
2026-12-02 15:49:22 UTC  READINGS  places=2 letters=4 seen_sha256=e2e6f0fa8ad833f5beeee4c2e57b23fd680a56a92f42ed37ad44d74afe743950
2026-12-02 15:50:08 UTC  CROP  X04 X04_c01.jpg scan_box=1488,1237,1663,1320 size=700x332 on=G03
2026-12-02 15:50:08 UTC  CROP  X05 X05_c01.jpg scan_box=1406,1502,1503,1604 size=666x700 on=G03
2026-12-02 15:50:08 UTC  CROP  X06 X06_c01.jpg scan_box=618,1647,881,1739 size=700x245 on=G04
2026-12-02 15:50:08 UTC  CROP  X07 X07_c01.jpg scan_box=540,1903,650,2010 size=700x681 on=G04
2026-12-02 15:50:09 UTC  CROP  X08 X08_c01.jpg scan_box=1364,1729,1656,1830 size=700x242 on=G04
2026-12-02 15:52:16 UTC  APPLY  places=2 changed=9 page_sha256=48d3fbc8a1fe47b7b1ef498ff286b3620b18164250c2a99c6aba02d459707d1e answers_sha256=7021ff68766f5cffba547f770cbf1cdbdfe5937b6b86a65680cfdd1c82e074c8 unknown_commands=0
2026-12-02 15:52:16 UTC  DONE  all conditions hold
```
