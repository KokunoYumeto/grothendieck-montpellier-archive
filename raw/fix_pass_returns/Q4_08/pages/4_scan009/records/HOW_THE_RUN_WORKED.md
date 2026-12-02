# How the run worked: Q4_08_4_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q4_08_4_009

Page: cote 4, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 12 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |

Changed without a close-up: P33 (none (G06 x1.00)).

## The log

```
2026-12-02 11:52:23 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=38
2026-12-02 11:53:36 UTC  CROP  P01 P01_c01.jpg scan_box=258,168,345,227 size=700x475
2026-12-02 11:53:36 UTC  CROP  P02 P02_c01.jpg scan_box=1611,170,1681,231 size=700x610
2026-12-02 11:53:36 UTC  CROP  P03 P03_c01.jpg scan_box=330,249,408,299 size=700x449
2026-12-02 11:53:36 UTC  CROP  P04 P04_c01.jpg scan_box=1247,383,1390,446 size=700x308
2026-12-02 11:53:37 UTC  CROP  P05 P05_c01.jpg scan_box=795,517,1055,601 size=700x226
2026-12-02 11:53:37 UTC  CROP  P06 P06_c01.jpg scan_box=1000,591,1675,698 size=700x111
2026-12-02 11:53:37 UTC  CROP  P07 P07_c01.jpg scan_box=1517,676,1682,729 size=700x225
2026-12-02 11:53:37 UTC  CROP  P10 P10_c01.jpg scan_box=1151,864,1452,936 size=700x167
2026-12-02 11:53:38 UTC  CROP  P11 P11_c01.jpg scan_box=1494,890,1682,941 size=700x190
2026-12-02 11:53:38 UTC  CROP  P12 P12_c01.jpg scan_box=669,945,882,1026 size=700x266
2026-12-02 11:53:38 UTC  CROP  P14 P14_c01.jpg scan_box=1008,1067,1180,1152 size=700x346
2026-12-02 11:53:38 UTC  CROP  P15 P15_c01.jpg scan_box=1565,1165,1682,1219 size=700x323
2026-12-02 11:53:38 UTC  CROP  P16 P16_c01.jpg scan_box=709,1200,895,1269 size=700x260
2026-12-02 11:53:38 UTC  CROP  P18 P18_c01.jpg scan_box=1101,1243,1269,1296 size=700x221
2026-12-02 11:53:39 UTC  CROP  P20 P20_c01.jpg scan_box=1495,1307,1682,1366 size=700x221
2026-12-02 11:53:39 UTC  CROP  P21 P21_c01.jpg scan_box=1347,1346,1640,1414 size=700x162
2026-12-02 11:53:39 UTC  CROP  P22 P22_c01.jpg scan_box=1551,1384,1682,1448 size=700x342
2026-12-02 11:53:39 UTC  CROP  P24 P24_c01.jpg scan_box=921,1446,1013,1513 size=700x510
2026-12-02 11:53:39 UTC  CROP  P30 P30_c01.jpg scan_box=1288,1594,1374,1658 size=700x521
2026-12-02 11:53:40 UTC  CROP  P31 P31_c01.jpg scan_box=1371,1583,1519,1654 size=700x336
2026-12-02 11:53:40 UTC  CROP  P32 P32_c01.jpg scan_box=1506,1598,1681,1661 size=700x252
2026-12-02 11:53:40 UTC  CROP  P34 P34_c01.jpg scan_box=989,1808,1070,1869 size=700x527
2026-12-02 11:53:40 UTC  CROP  P35 P35_c01.jpg scan_box=1075,1804,1343,1874 size=700x183
2026-12-02 11:53:40 UTC  CROP  P36 P36_c01.jpg scan_box=494,1944,579,2001 size=700x469
2026-12-02 11:53:40 UTC  CROP  P37 P37_c01.jpg scan_box=580,1924,678,1997 size=700x521
2026-12-02 11:54:52 UTC  CROP  P06 P06_c02.jpg scan_box=222,630,983,694 size=700x59
2026-12-02 11:54:52 UTC  CROP  X01 X01_c01.jpg scan_box=509,1594,710,1643 size=700x171 on=G06
2026-12-02 11:55:52 UTC  READINGS  places=26 letters=49 seen_sha256=1da0fc9d7c2da1c024f56a22a48a7f0360b357014795cf9fb52b04e9cd08faee
2026-12-02 12:05:39 UTC  APPLY  places=26 changed=16 page_sha256=714e77cd8a0a59ea2afce30ebf0926f5fe70e57499a6eaf4994e5671b23ce481 answers_sha256=10fcae1e5ab0ac27fbc47a874f237a5187c58b4972ca5d5d4a346c1023f7e550 unknown_commands=0
2026-12-02 12:05:39 UTC  DONE  all conditions hold
2026-12-02 12:19:56 UTC  DONE  all conditions hold
```
