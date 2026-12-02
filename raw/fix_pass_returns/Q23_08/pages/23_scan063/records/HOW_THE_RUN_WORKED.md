# How the run worked: Q23_08_23_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_08_23_063

Page: cote 23, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 11:52:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:11 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=45
2026-12-02 11:35:12 UTC  CROP  P01 P01_c01.jpg scan_box=1347,22,1488,83 size=700x303
2026-12-02 11:35:12 UTC  CROP  P02 P02_c01.jpg scan_box=780,92,847,148 size=700x585
2026-12-02 11:35:12 UTC  CROP  P08 P08_c01.jpg scan_box=58,585,131,661 size=672x700
2026-12-02 11:35:12 UTC  CROP  P09 P09_c01.jpg scan_box=129,583,235,681 size=700x647
2026-12-02 11:35:12 UTC  CROP  P15 P15_c01.jpg scan_box=326,795,933,867 size=700x83
2026-12-02 11:35:13 UTC  CROP  P15 P15_c02.jpg scan_box=326,863,962,922 size=700x65
2026-12-02 11:35:13 UTC  CROP  P19 P19_c01.jpg scan_box=682,989,747,1036 size=700x506
2026-12-02 11:35:13 UTC  CROP  P21 P21_c01.jpg scan_box=1059,982,1446,1043 size=700x110
2026-12-02 11:35:13 UTC  CROP  P22 P22_c01.jpg scan_box=387,1056,527,1115 size=700x295
2026-12-02 11:35:13 UTC  CROP  P23 P23_c01.jpg scan_box=583,1055,953,1112 size=700x108
2026-12-02 11:35:13 UTC  CROP  P27 P27_c01.jpg scan_box=1366,1042,1645,1141 size=700x248
2026-12-02 11:35:14 UTC  CROP  P28 P28_c01.jpg scan_box=393,1168,617,1228 size=700x188
2026-12-02 11:35:14 UTC  CROP  P30 P30_c01.jpg scan_box=516,1343,925,1448 size=700x180
2026-12-02 11:35:14 UTC  CROP  P31 P31_c01.jpg scan_box=1041,1365,1157,1415 size=700x302
2026-12-02 11:35:14 UTC  CROP  P33 P33_c01.jpg scan_box=406,1434,564,1496 size=700x275
2026-12-02 11:35:14 UTC  CROP  P36 P36_c01.jpg scan_box=631,1550,702,1617 size=700x661
2026-12-02 11:35:14 UTC  CROP  P36 P36_c02.jpg scan_box=1229,1547,1402,1615 size=700x275
2026-12-02 11:35:14 UTC  CROP  P37 P37_c01.jpg scan_box=666,1738,726,1793 size=700x642
2026-12-02 11:35:15 UTC  CROP  P38 P38_c01.jpg scan_box=423,1801,574,1863 size=700x287
2026-12-02 11:35:15 UTC  CROP  P44 P44_c01.jpg scan_box=514,1922,573,1982 size=688x700
2026-12-02 11:35:15 UTC  CROP  P45 P45_c01.jpg scan_box=287,1982,646,2053 size=700x138
2026-12-02 11:35:15 UTC  CROP  P45 P45_c02.jpg scan_box=276,2050,422,2126 size=700x364
2026-12-02 11:35:15 UTC  CROP  P46 P46_c01.jpg scan_box=34,578,236,686 size=700x374 on=G02
2026-12-02 11:35:16 UTC  CROP  P47 P47_c01.jpg scan_box=16,749,293,1011 size=700x662 on=G02
2026-12-02 11:35:16 UTC  CROP  P48 P48_c01.jpg scan_box=1594,933,1654,1119 size=226x700 on=G03
2026-12-02 11:36:33 UTC  READINGS  places=23 letters=46 seen_sha256=165b061962924ec790a6ce133527a26f7de737d5261c82bd1135e4e8e441f56a
2026-12-02 11:38:19 UTC  CROP  P46 P46_c02.jpg scan_box=16,749,286,1010 size=700x677 on=G02
2026-12-02 11:38:19 UTC  CROP  P47 P47_c02.jpg scan_box=1604,933,1654,983 size=700x700 on=G03
2026-12-02 11:39:45 UTC  APPLY  places=23 changed=7 page_sha256=9d6bd2cf1384f62bf3dfb5493c9984dface162a470cc9780bf4655c68d299744 answers_sha256=9464bf7195c86869744e90d6e4693c5bf6fe1e6ae60f3326d0b3d9f87319cb3d unknown_commands=0
2026-12-02 11:39:45 UTC  DONE  all conditions hold
2026-12-02 11:52:34 UTC  DONE  all conditions hold
```
