# How the run worked: Q119_12_119_157

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_12_119_157

Page: cote 119, scan 157. Written by tools/done.py from out/progress.log, 2026-12-02 19:48:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 18 |
| low | 7 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:38:24 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=18
2026-12-02 19:39:41 UTC  CROP  P01 P01_c01.jpg scan_box=39,6,126,77 size=700x571
2026-12-02 19:39:41 UTC  CROP  P03 P03_c01.jpg scan_box=832,11,1161,91 size=700x170
2026-12-02 19:39:41 UTC  CROP  P04 P04_c01.jpg scan_box=393,183,983,302 size=700x141 on=G01
2026-12-02 19:39:42 UTC  CROP  P04 P04_c02.jpg scan_box=394,256,865,356 size=700x149 on=G01
2026-12-02 19:39:43 UTC  CROP  P06 P06_c01.jpg scan_box=314,352,409,465 size=588x700 on=G01
2026-12-02 19:39:43 UTC  CROP  P08 P08_c01.jpg scan_box=217,451,462,586 size=700x386 on=G02
2026-12-02 19:39:43 UTC  CROP  P12 P12_c01.jpg scan_box=674,426,922,572 size=700x412 on=G02
2026-12-02 19:39:44 UTC  CROP  P14 P14_c01.jpg scan_box=40,574,337,710 size=700x321 on=G03
2026-12-02 19:39:44 UTC  CROP  P14 P14_c02.jpg scan_box=510,617,1008,699 size=700x115 on=G03
2026-12-02 19:39:45 UTC  CROP  P18 P18_c01.jpg scan_box=586,795,773,855 size=700x225
2026-12-02 19:39:45 UTC  CROP  P19 P19_c01.jpg scan_box=5,1003,102,1157 size=441x700 on=G03
2026-12-02 19:39:46 UTC  CROP  P20 P20_c01.jpg scan_box=812,1123,1032,1201 size=700x248 on=G03
2026-12-02 19:39:46 UTC  CROP  P21 P21_c01.jpg scan_box=112,1035,398,1156 size=700x296 on=G03
2026-12-02 19:39:47 UTC  CROP  P22 P22_c01.jpg scan_box=302,1200,397,1265 size=700x479
2026-12-02 19:39:47 UTC  CROP  P24 P24_c01.jpg scan_box=823,1345,1148,1395 size=700x108 on=G04
2026-12-02 19:39:47 UTC  CROP  P25 P25_c01.jpg scan_box=1245,1279,1569,1414 size=700x292 on=G04
2026-12-02 19:39:48 UTC  CROP  P26 P26_c01.jpg scan_box=345,1399,412,1449 size=700x522 on=G04
2026-12-02 19:39:48 UTC  CROP  P27 P27_c01.jpg scan_box=193,1487,262,1556 size=700x700 on=G04
2026-12-02 19:39:49 UTC  CROP  P28 P28_c01.jpg scan_box=478,1492,555,1565 size=700x664 on=G05
2026-12-02 19:39:49 UTC  CROP  P29 P29_c01.jpg scan_box=195,1617,287,1687 size=700x533 on=G05
2026-12-02 19:39:49 UTC  CROP  P30 P30_c01.jpg scan_box=337,1646,408,1704 size=700x572 on=G05
2026-12-02 19:39:50 UTC  CROP  P31 P31_c01.jpg scan_box=214,1982,477,2049 size=700x178 on=G06
2026-12-02 19:39:50 UTC  CROP  P32 P32_c01.jpg scan_box=907,1750,1287,1869 size=700x219
2026-12-02 19:39:51 UTC  CROP  P33 P33_c01.jpg scan_box=360,1853,531,1943 size=700x368
2026-12-02 19:39:52 UTC  CROP  P34 P34_c01.jpg scan_box=533,2073,734,2146 size=700x254
2026-12-02 19:39:52 UTC  CROP  P35 P35_c01.jpg scan_box=863,1927,1223,2025 size=700x191
2026-12-02 19:39:53 UTC  CROP  P35 P35_c02.jpg scan_box=1195,1922,1553,2016 size=700x184
2026-12-02 19:39:54 UTC  CROP  P36 P36_c01.jpg scan_box=1173,2094,1312,2185 size=700x458
2026-12-02 19:40:47 UTC  READINGS  places=30 letters=56 seen_sha256=f59d6bdb9444bd91868f0e0e021ef37a18daafccccf86a935a0f6a448b78b140
2026-12-02 19:42:02 UTC  CROP  P37 P37_c01.jpg scan_box=1377,41,1661,232 size=700x471 on=G01
2026-12-02 19:42:03 UTC  CROP  P39 P39_c01.jpg scan_box=1078,533,1569,652 size=700x170 on=G03
2026-12-02 19:42:03 UTC  CROP  P40 P40_c01.jpg scan_box=1257,994,1659,1271 size=700x482 on=G03
2026-12-02 19:42:03 UTC  CROP  P42 P42_c01.jpg scan_box=194,2180,807,2307 size=700x145 on=G06
2026-12-02 19:42:03 UTC  CROP  P41 P41_c01.jpg scan_box=1256,1467,1650,1609 size=700x252 on=G05
2026-12-02 19:45:48 UTC  APPLY-STOPPED  rows P25 and P41 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 19:47:13 UTC  APPLY  places=30 changed=12 page_sha256=fe69dd531d603040c105b8743dbfa107c94e00fa431f2a6de76a1c94e4f256be answers_sha256=21e03ae8a7c1753078bcd750c34be88c07646b635ca046a4f4f1f3856ebe8651 unknown_commands=1
2026-12-02 19:47:13 UTC  DONE  all conditions hold
2026-12-02 19:48:31 UTC  DONE  all conditions hold
```
