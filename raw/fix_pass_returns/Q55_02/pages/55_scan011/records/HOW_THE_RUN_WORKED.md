# How the run worked: Q55_02_55_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_02_55_011

Page: cote 55, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:08:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:53:46 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=46
2026-12-02 08:55:16 UTC  CROP  P06 P06_c01.jpg scan_box=1324,310,1693,387 size=700x146
2026-12-02 08:55:16 UTC  CROP  P10 P10_c01.jpg scan_box=1063,450,1679,521 size=700x81
2026-12-02 08:55:16 UTC  CROP  P11 P11_c01.jpg scan_box=1544,520,1610,582 size=700x658
2026-12-02 08:55:16 UTC  CROP  P12 P12_c01.jpg scan_box=1148,574,1319,666 size=700x377
2026-12-02 08:55:17 UTC  CROP  P13 P13_c01.jpg scan_box=1431,592,1499,658 size=700x679
2026-12-02 08:55:17 UTC  CROP  P14 P14_c01.jpg scan_box=953,728,1031,792 size=700x574
2026-12-02 08:55:17 UTC  CROP  P15 P15_c01.jpg scan_box=733,787,1321,864 size=700x92
2026-12-02 08:55:17 UTC  CROP  P21 P21_c01.jpg scan_box=1371,1268,1572,1330 size=700x216
2026-12-02 08:55:17 UTC  CROP  P32 P32_c01.jpg scan_box=942,1469,1507,1551 size=700x102
2026-12-02 08:55:17 UTC  CROP  P33 P33_c01.jpg scan_box=881,1591,1260,1680 size=700x164
2026-12-02 08:55:18 UTC  CROP  P34 P34_c01.jpg scan_box=479,1667,557,1740 size=700x655
2026-12-02 08:55:18 UTC  CROP  P35 P35_c01.jpg scan_box=807,1669,1036,1736 size=700x205
2026-12-02 08:55:18 UTC  CROP  P36 P36_c01.jpg scan_box=1031,1665,1447,1738 size=700x123
2026-12-02 08:55:18 UTC  CROP  P37 P37_c01.jpg scan_box=446,1737,569,1803 size=700x376
2026-12-02 08:55:18 UTC  CROP  P43 P43_c01.jpg scan_box=776,1878,893,1953 size=700x449
2026-12-02 08:55:18 UTC  CROP  P46 P46_c01.jpg scan_box=1083,2023,1650,2094 size=700x88
2026-12-02 08:55:19 UTC  CROP  P47 P47_c01.jpg scan_box=53,168,285,442 size=593x700 on=G01
2026-12-02 08:56:43 UTC  READINGS  places=18 letters=36 seen_sha256=4b7a01b763de278b3acd83aa429ea6a95f5768e63b7d7c3684ce2848f1bcd897
2026-12-02 08:57:34 UTC  CROP  P34 P34_c02.jpg scan_box=1362,1192,1528,1255 size=700x266 on=G03
2026-12-02 08:57:34 UTC  CROP  P43 P43_c02.jpg scan_box=799,1779,870,1856 size=645x700 on=G04
2026-12-02 08:57:34 UTC  CROP  X01 X01_c01.jpg scan_box=286,976,714,1055 size=700x129 on=page.jpg
2026-12-02 08:57:35 UTC  CROP  X02 X02_c01.jpg scan_box=490,1109,1138,1188 size=700x85 on=page.jpg
2026-12-02 08:59:22 UTC  APPLY  places=18 changed=2 page_sha256=1530ffeb703b3a2619d9d834023bd3cb897b61517f8d02299c09ef50c0833ac0 answers_sha256=096a3b032b02bf1d39d8b6a23a06fda9bb3222bc3d8579db5be68a11f8b60876 unknown_commands=0
2026-12-02 08:59:22 UTC  DONE  all conditions hold
2026-12-02 09:08:34 UTC  DONE  all conditions hold
```
