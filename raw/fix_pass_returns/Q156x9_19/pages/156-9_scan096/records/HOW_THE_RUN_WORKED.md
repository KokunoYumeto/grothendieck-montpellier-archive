# How the run worked: Q156x9_19_156-9_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_19_156-9_096

Page: cote 156-9, scan 96. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 22 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:28:38 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=39
2026-12-03 14:30:30 UTC  CROP  P01 P01_c01.jpg scan_box=469,188,771,268 size=700x185
2026-12-03 14:30:30 UTC  CROP  P02 P02_c01.jpg scan_box=1315,274,1464,347 size=700x343
2026-12-03 14:30:31 UTC  CROP  P03 P03_c01.jpg scan_box=770,362,885,442 size=700x487
2026-12-03 14:30:31 UTC  CROP  P04 P04_c01.jpg scan_box=258,521,546,587 size=700x160
2026-12-03 14:30:31 UTC  CROP  P05 P05_c01.jpg scan_box=264,587,592,665 size=700x166
2026-12-03 14:30:32 UTC  CROP  P06 P06_c01.jpg scan_box=688,545,1120,637 size=700x149
2026-12-03 14:30:32 UTC  CROP  P09 P09_c01.jpg scan_box=302,725,780,807 size=700x120
2026-12-03 14:30:33 UTC  CROP  P10 P10_c01.jpg scan_box=649,747,1223,833 size=700x105
2026-12-03 14:30:33 UTC  CROP  P11 P11_c01.jpg scan_box=1121,687,1268,755 size=700x324
2026-12-03 14:30:33 UTC  CROP  P12 P12_c01.jpg scan_box=1330,685,1499,754 size=700x286
2026-12-03 14:30:34 UTC  CROP  P13 P13_c01.jpg scan_box=404,831,487,887 size=700x472
2026-12-03 14:30:34 UTC  CROP  P15 P15_c01.jpg scan_box=1038,799,1169,863 size=700x342
2026-12-03 14:30:34 UTC  CROP  P17 P17_c01.jpg scan_box=1288,864,1582,938 size=700x176
2026-12-03 14:30:35 UTC  CROP  P21 P21_c01.jpg scan_box=287,1132,578,1211 size=700x190
2026-12-03 14:30:35 UTC  CROP  P23 P23_c01.jpg scan_box=281,1199,570,1283 size=700x203
2026-12-03 14:30:36 UTC  CROP  P24 P24_c01.jpg scan_box=523,1276,980,1396 size=700x184
2026-12-03 14:30:36 UTC  CROP  P25 P25_c01.jpg scan_box=532,1371,866,1472 size=700x212
2026-12-03 14:30:36 UTC  CROP  P28 P28_c01.jpg scan_box=440,1557,763,1668 size=700x241
2026-12-03 14:30:37 UTC  CROP  P29 P29_c01.jpg scan_box=513,1639,759,1724 size=700x242
2026-12-03 14:30:37 UTC  CROP  P30 P30_c01.jpg scan_box=741,1624,902,1693 size=700x300
2026-12-03 14:30:37 UTC  CROP  P33 P33_c01.jpg scan_box=285,1944,420,2021 size=700x399
2026-12-03 14:30:38 UTC  CROP  P34 P34_c01.jpg scan_box=722,1839,1308,2003 size=700x196
2026-12-03 14:30:38 UTC  CROP  P35 P35_c01.jpg scan_box=1159,1892,1413,2000 size=700x298
2026-12-03 14:30:38 UTC  CROP  P37 P37_c01.jpg scan_box=396,1997,693,2136 size=700x328
2026-12-03 14:30:39 UTC  CROP  P37 P37_c02.jpg scan_box=936,1988,1204,2095 size=700x279
2026-12-03 14:30:39 UTC  CROP  P38 P38_c01.jpg scan_box=281,2118,421,2195 size=700x385
2026-12-03 14:30:40 UTC  CROP  P39 P39_c01.jpg scan_box=316,2177,657,2267 size=700x185
2026-12-03 14:30:40 UTC  CROP  P39 P39_c02.jpg scan_box=1103,2123,1554,2328 size=700x318
2026-12-03 14:32:12 UTC  READINGS  places=26 letters=51 seen_sha256=ce3004b317a789e774a2bae2c7b3a3681c7c344374eb7d724cfae4fd44e49e62
2026-12-03 14:33:48 UTC  CROP  X01 X01_c01.jpg scan_box=801,704,1059,767 size=700x171 on=G02
2026-12-03 14:33:48 UTC  CROP  P34 P34_c02.jpg scan_box=1044,1850,1100,1909 size=664x700 on=G04
2026-12-03 14:33:48 UTC  CROP  P24 P24_c02.jpg scan_box=1040,1309,1123,1366 size=700x481 on=G03
2026-12-03 14:36:53 UTC  APPLY  places=26 changed=18 page_sha256=188244cb919e3390563a8c57aee6b256dc369529d84c91eefaaba6b8aed2c43c answers_sha256=4b3589c9a35755c8f2f275606d03d4fabc0547a7934c91db2432ea9ed407f6ed unknown_commands=0
2026-12-03 14:36:53 UTC  DONE  all conditions hold
2026-12-03 14:40:56 UTC  DONE  all conditions hold
2026-12-03 14:49:37 UTC  DONE  all conditions hold
```
