# How the run worked: Q156x9_06_156-9_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_06_156-9_027

Page: cote 156-9, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 14:51:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:44:08 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=18
2026-12-03 14:45:39 UTC  CROP  P01 P01_c01.jpg scan_box=721,372,1176,501 size=700x198
2026-12-03 14:45:39 UTC  CROP  P02 P02_c01.jpg scan_box=1318,603,1666,687 size=700x169
2026-12-03 14:45:39 UTC  CROP  P03 P03_c01.jpg scan_box=902,687,1308,760 size=700x126
2026-12-03 14:45:39 UTC  CROP  P05 P05_c01.jpg scan_box=778,1197,972,1307 size=700x397
2026-12-03 14:45:39 UTC  CROP  P06 P06_c01.jpg scan_box=1126,1284,1655,1422 size=700x183
2026-12-03 14:45:40 UTC  CROP  P07 P07_c01.jpg scan_box=684,1490,761,1557 size=700x609
2026-12-03 14:45:40 UTC  CROP  P08 P08_c01.jpg scan_box=1540,1411,1674,1515 size=700x543
2026-12-03 14:45:40 UTC  CROP  P09 P09_c01.jpg scan_box=464,1689,560,1790 size=665x700
2026-12-03 14:45:40 UTC  CROP  P12 P12_c01.jpg scan_box=309,1903,661,1974 size=700x141
2026-12-03 14:45:40 UTC  CROP  P13 P13_c01.jpg scan_box=437,1982,643,2072 size=700x306
2026-12-03 14:45:40 UTC  CROP  P14 P14_c01.jpg scan_box=855,1941,979,2034 size=700x525
2026-12-03 14:45:40 UTC  CROP  P15 P15_c01.jpg scan_box=1116,1842,1663,1951 size=700x139
2026-12-03 14:45:41 UTC  CROP  P16 P16_c01.jpg scan_box=777,2069,1058,2154 size=700x212
2026-12-03 14:45:41 UTC  CROP  P17 P17_c01.jpg scan_box=1304,2037,1580,2138 size=700x256
2026-12-03 14:45:41 UTC  CROP  P18 P18_c01.jpg scan_box=584,2214,844,2318 size=700x280
2026-12-03 14:45:41 UTC  CROP  P18 P18_c02.jpg scan_box=834,2214,1060,2310 size=700x297
2026-12-03 14:45:41 UTC  CROP  P18 P18_c03.jpg scan_box=1272,2215,1651,2341 size=700x233
2026-12-03 14:45:42 UTC  CROP  P19 P19_c01.jpg scan_box=0,1949,449,2181 size=700x362 on=G04
2026-12-03 14:45:42 UTC  CROP  P20 P20_c01.jpg scan_box=29,2179,213,2303 size=700x472
2026-12-03 14:45:42 UTC  CROP  P21 P21_c01.jpg scan_box=22,2301,128,2350 size=700x324
2026-12-03 14:47:25 UTC  READINGS  places=18 letters=35 seen_sha256=049bc1c7dfef30b04678f5e00a65032572958ced2d9499b4256bded6f0312bdc
2026-12-03 14:49:34 UTC  CROP-REFUSED  P21 used=20 cap=20
2026-12-03 14:51:52 UTC  APPLY  places=18 changed=11 page_sha256=34e7e42a87a07976e4fc0b8f3256231c15090904962e7c3b9b8eda3d05ce0df2 answers_sha256=e4693ad1ef2c0d1b234c7030aa4a406ca8bf6713cdce3bdd614ee781e2fe86d8 unknown_commands=0
2026-12-03 14:51:52 UTC  DONE  all conditions hold
```
