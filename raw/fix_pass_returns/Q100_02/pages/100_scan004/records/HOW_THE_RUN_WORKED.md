# How the run worked: Q100_02_100_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_02_100_004

Page: cote 100, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:18:07 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=32
2026-12-02 12:19:46 UTC  CROP  P04 P04_c01.jpg scan_box=198,165,339,261 size=700x477
2026-12-02 12:19:46 UTC  CROP  P06 P06_c01.jpg scan_box=589,180,839,254 size=700x207
2026-12-02 12:19:46 UTC  CROP  P07 P07_c01.jpg scan_box=977,172,1061,241 size=700x575
2026-12-02 12:19:46 UTC  CROP  P08 P08_c01.jpg scan_box=980,175,1186,246 size=700x241
2026-12-02 12:19:47 UTC  CROP  P09 P09_c01.jpg scan_box=456,265,770,337 size=700x161
2026-12-02 12:19:47 UTC  CROP  P10 P10_c01.jpg scan_box=892,262,982,329 size=700x521
2026-12-02 12:19:47 UTC  CROP  P11 P11_c01.jpg scan_box=1216,255,1469,335 size=700x221
2026-12-02 12:19:47 UTC  CROP  P12 P12_c01.jpg scan_box=679,362,1295,487 size=700x142 on=G02
2026-12-02 12:19:47 UTC  CROP  P15 P15_c01.jpg scan_box=1349,388,1617,468 size=700x209
2026-12-02 12:19:47 UTC  CROP  P16 P16_c01.jpg scan_box=845,483,1147,567 size=700x195
2026-12-02 12:19:48 UTC  CROP  P17 P17_c01.jpg scan_box=226,576,458,645 size=700x208
2026-12-02 12:19:48 UTC  CROP  P19 P19_c01.jpg scan_box=506,840,596,895 size=700x428
2026-12-02 12:19:48 UTC  CROP  P20 P20_c01.jpg scan_box=363,891,481,945 size=700x320
2026-12-02 12:19:48 UTC  CROP  P21 P21_c01.jpg scan_box=737,848,1060,922 size=700x160
2026-12-02 12:19:48 UTC  CROP  P22 P22_c01.jpg scan_box=408,919,564,980 size=700x274
2026-12-02 12:19:48 UTC  CROP  P24 P24_c01.jpg scan_box=916,908,1465,1026 size=700x150
2026-12-02 12:19:49 UTC  CROP  P24 P24_c02.jpg scan_box=1173,1320,1589,1441 size=700x204
2026-12-02 12:19:49 UTC  CROP  P25 P25_c01.jpg scan_box=1287,1563,1518,1635 size=700x218 on=G05
2026-12-02 12:19:49 UTC  CROP  P27 P27_c01.jpg scan_box=542,1589,756,1701 size=700x366
2026-12-02 12:19:49 UTC  CROP  P28 P28_c01.jpg scan_box=780,1647,880,1710 size=700x441 on=G05
2026-12-02 12:19:49 UTC  CROP  P29 P29_c01.jpg scan_box=1037,1686,1158,1778 size=700x532
2026-12-02 12:19:49 UTC  CROP  P30 P30_c01.jpg scan_box=1355,1665,1636,1758 size=700x232
2026-12-02 12:19:50 UTC  CROP  P31 P31_c01.jpg scan_box=1037,1894,1136,1965 size=700x502
2026-12-02 12:19:50 UTC  CROP  P32 P32_c01.jpg scan_box=1430,1854,1585,1953 size=700x447
2026-12-02 12:21:29 UTC  CROP  X01 X01_c01.jpg scan_box=948,913,1383,1011 size=700x158 on=G04
2026-12-02 12:21:30 UTC  READINGS  places=25 letters=49 seen_sha256=92fcdafae0fc43041c1f71ba254683be6772e43764eef7ffb6358c34698d356f
2026-12-02 12:24:46 UTC  APPLY  places=25 changed=13 page_sha256=0d044c8b5d8a1a5c3908f55f9081913f66aa54ed2a131aba43a9a6a64c002368 answers_sha256=201db125fe6dd96c9d813e30c71399fcac525fdec7206a8fe6714ddca5ec08fe unknown_commands=0
2026-12-02 12:24:46 UTC  DONE  all conditions hold
2026-12-02 12:51:00 UTC  DONE  all conditions hold
```
