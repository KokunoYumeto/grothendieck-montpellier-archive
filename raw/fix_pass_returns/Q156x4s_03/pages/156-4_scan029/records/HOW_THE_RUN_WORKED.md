# How the run worked: Q156x4s_03_156-4_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_03_156-4_029

Page: cote 156-4, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 13 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: P14 (none (G04 x0.92)).

## The log

```
2026-12-02 15:46:52 UTC  PLACES  places=18 pictures=8 his=1 placed_by_map=20
2026-12-02 15:48:26 UTC  CROP  P01 P01_c01.jpg scan_box=666,71,742,150 size=673x700
2026-12-02 15:48:26 UTC  CROP  P03 P03_c01.jpg scan_box=644,637,728,713 size=700x633
2026-12-02 15:48:26 UTC  CROP  P04 P04_c01.jpg scan_box=712,606,816,663 size=700x384
2026-12-02 15:48:26 UTC  CROP  P06 P06_c01.jpg scan_box=923,697,1051,756 size=700x323
2026-12-02 15:48:26 UTC  CROP  P07 P07_c01.jpg scan_box=1079,681,1274,752 size=700x255
2026-12-02 15:48:27 UTC  CROP  P08 P08_c01.jpg scan_box=1121,823,1647,887 size=700x85
2026-12-02 15:48:27 UTC  CROP  P09 P09_c01.jpg scan_box=818,836,1055,909 size=700x216
2026-12-02 15:48:27 UTC  CROP  P10 P10_c01.jpg scan_box=879,894,980,1000 size=667x700
2026-12-02 15:48:27 UTC  CROP  P13 P13_c01.jpg scan_box=318,1390,570,1482 size=700x256
2026-12-02 15:48:27 UTC  CROP  P15 P15_c01.jpg scan_box=1141,1368,1565,1453 size=700x140
2026-12-02 15:48:27 UTC  CROP  P16 P16_c01.jpg scan_box=1303,1510,1486,1587 size=700x295
2026-12-02 15:48:28 UTC  CROP  P17 P17_c01.jpg scan_box=313,1637,866,1724 size=700x110
2026-12-02 15:48:28 UTC  CROP  P18 P18_c01.jpg scan_box=1371,1592,1655,1677 size=700x210
2026-12-02 15:48:28 UTC  CROP  P19 P19_c01.jpg scan_box=794,1730,1629,1823 size=700x78
2026-12-02 15:48:28 UTC  CROP  P21 P21_c01.jpg scan_box=21,585,461,1124 size=571x700
2026-12-02 15:48:28 UTC  CROP  P22 P22_c01.jpg scan_box=26,1026,764,1655 size=700x597 on=M01
2026-12-02 15:48:28 UTC  CROP  P23 P23_c01.jpg scan_box=11,1518,894,2263 size=700x591 on=M01
2026-12-02 15:48:29 UTC  CROP  X01 X01_c01.jpg scan_box=418,735,857,827 size=700x147 on=G03
2026-12-02 15:49:06 UTC  CROP  P08 P08_c02.jpg scan_box=1186,844,1362,886 size=700x167
2026-12-02 15:49:22 UTC  CROP  P23 P23_c02.jpg scan_box=3,1821,702,2328 size=700x508 on=page.jpg
2026-12-02 15:50:52 UTC  READINGS  places=18 letters=23 seen_sha256=6d33b05ba79008d8cbb5f1456da963759974bbc3c98a70db58d0c45fbaa867ac
2026-12-02 15:53:12 UTC  CROP  X02 X02_c01.jpg scan_box=1098,611,1282,693 size=700x312 on=G02
2026-12-02 15:56:37 UTC  APPLY  places=18 changed=13 page_sha256=3d39929cbe5fa358573c99d1bb28bcf9fa4b8858b3b35d6fc56c726a689bf0c1 answers_sha256=80955d693f5bde66bc8b9ef70b4f9402842c780b1b8c87063328890e9dde5dee unknown_commands=0
2026-12-02 15:56:38 UTC  DONE  all conditions hold
```
