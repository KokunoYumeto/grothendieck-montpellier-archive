# How the run worked: Q154_05_154_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_05_154_069

Page: cote 154, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 09:08:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 14 |

Changed without a close-up: P25 (none (G03 x0.49)).

## The log

```
2026-12-02 08:56:07 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=33
2026-12-02 08:57:09 UTC  CROP  P01 P01_c01.jpg scan_box=1657,334,1792,424 size=700x467
2026-12-02 08:57:09 UTC  CROP  P02 P02_c01.jpg scan_box=1113,376,1635,466 size=700x121
2026-12-02 08:57:09 UTC  CROP  P02 P02_c02.jpg scan_box=1633,367,2029,459 size=700x163
2026-12-02 08:57:10 UTC  CROP  P03 P03_c01.jpg scan_box=261,549,850,629 size=700x95
2026-12-02 08:57:10 UTC  CROP  P04 P04_c01.jpg scan_box=925,549,1252,622 size=700x156
2026-12-02 08:57:10 UTC  CROP  P05 P05_c01.jpg scan_box=653,643,1025,748 size=700x198
2026-12-02 08:57:10 UTC  CROP  P06 P06_c01.jpg scan_box=1210,623,1451,742 size=700x346
2026-12-02 08:57:10 UTC  CROP  P07 P07_c01.jpg scan_box=1555,729,1828,816 size=700x223
2026-12-02 08:57:10 UTC  CROP  P09 P09_c01.jpg scan_box=1265,804,2013,970 size=700x155
2026-12-02 08:57:11 UTC  CROP  P12 P12_c01.jpg scan_box=767,1072,1291,1223 size=700x202
2026-12-02 08:57:11 UTC  CROP  P13 P13_c01.jpg scan_box=1788,1049,2019,1140 size=700x276
2026-12-02 08:57:11 UTC  CROP  P17 P17_c01.jpg scan_box=676,1518,1130,1653 size=700x208 on=G03
2026-12-02 08:57:11 UTC  CROP  P18 P18_c01.jpg scan_box=523,1651,922,1774 size=700x216
2026-12-02 08:57:11 UTC  CROP  P19 P19_c01.jpg scan_box=1077,1582,1257,1715 size=700x517
2026-12-02 08:57:12 UTC  CROP  P21 P21_c01.jpg scan_box=964,1714,1459,1831 size=700x165
2026-12-02 08:57:12 UTC  CROP  P22 P22_c01.jpg scan_box=1098,2053,1300,2115 size=700x215 on=G04
2026-12-02 08:57:12 UTC  CROP  P24 P24_c01.jpg scan_box=1138,1792,1544,1909 size=700x202 on=G04
2026-12-02 08:57:12 UTC  CROP  P26 P26_c01.jpg scan_box=1922,1915,2109,2022 size=700x401 on=G04
2026-12-02 08:57:13 UTC  CROP  P29 P29_c01.jpg scan_box=2326,808,2696,917 size=700x206 on=G02
2026-12-02 08:57:13 UTC  CROP  P30 P30_c01.jpg scan_box=2260,1104,2683,1215 size=700x184 on=G03
2026-12-02 08:57:13 UTC  CROP  P31 P31_c01.jpg scan_box=2190,1265,2884,1372 size=700x108 on=G03
2026-12-02 08:57:13 UTC  CROP  P33 P33_c01.jpg scan_box=2197,1500,2814,1700 size=700x227 on=G03
2026-12-02 08:57:13 UTC  CROP  P34 P34_c01.jpg scan_box=46,2093,249,2219 size=700x434 on=page.jpg
2026-12-02 08:58:06 UTC  CROP  P28 P28_c01.jpg scan_box=2420,273,2922,362 size=700x124 on=G01
2026-12-02 08:58:06 UTC  CROP  P22 P22_c02.jpg scan_box=1669,1695,1961,1795 size=700x240 on=G04
2026-12-02 08:58:06 UTC  CROP  X01 X01_c01.jpg scan_box=902,325,1077,408 size=700x332 on=G01
2026-12-02 08:58:52 UTC  READINGS  places=24 letters=46 seen_sha256=338c6043cdc49ee59732ad52b2a750265d3bd76d78cb668f71c86ae14d2732ea
2026-12-02 09:00:31 UTC  CROP  X02 X02_c01.jpg scan_box=752,1504,1363,1629 size=700x143 on=G03
2026-12-02 09:01:58 UTC  APPLY  places=24 changed=12 page_sha256=0db19f53c56fa75d94170158fa3ce5165d9623b43883836355d21433d89d3fc2 answers_sha256=70e76e7a03f9780eca6116bea4b77fdccf99c0c2f91ebfa0e7216dc807d43f61 unknown_commands=0
2026-12-02 09:01:58 UTC  DONE  all conditions hold
2026-12-02 09:08:21 UTC  DONE  all conditions hold
```
