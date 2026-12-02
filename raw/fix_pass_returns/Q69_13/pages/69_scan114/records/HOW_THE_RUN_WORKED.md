# How the run worked: Q69_13_69_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_13_69_114

Page: cote 69, scan 114. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 21 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:30 UTC  PLACES  places=28 pictures=7 his=0 placed_by_map=42
2026-12-02 11:43:04 UTC  CROP  P09 P09_c01.jpg scan_box=601,447,831,500 size=700x161
2026-12-02 11:43:05 UTC  CROP  P10 P10_c01.jpg scan_box=156,500,480,681 size=700x391
2026-12-02 11:43:05 UTC  CROP  P10 P10_c02.jpg scan_box=1023,529,1626,631 size=700x118
2026-12-02 11:43:05 UTC  CROP  P12 P12_c01.jpg scan_box=1395,692,1575,761 size=700x268
2026-12-02 11:43:05 UTC  CROP  P13 P13_c01.jpg scan_box=1240,753,1539,828 size=700x176
2026-12-02 11:43:05 UTC  CROP  P15 P15_c01.jpg scan_box=628,952,696,1032 size=595x700
2026-12-02 11:43:06 UTC  CROP  P16 P16_c01.jpg scan_box=168,1036,354,1177 size=700x531 on=G04
2026-12-02 11:43:06 UTC  CROP  P17 P17_c01.jpg scan_box=361,1086,439,1146 size=700x538 on=G04
2026-12-02 11:43:06 UTC  CROP  P18 P18_c01.jpg scan_box=653,1088,1072,1178 size=700x150
2026-12-02 11:43:06 UTC  CROP  P18 P18_c02.jpg scan_box=1093,1115,1275,1175 size=700x231
2026-12-02 11:43:06 UTC  CROP  P19 P19_c01.jpg scan_box=925,1228,1185,1301 size=700x197 on=G05
2026-12-02 11:43:06 UTC  CROP  P21 P21_c01.jpg scan_box=441,1330,617,1400 size=700x278
2026-12-02 11:43:07 UTC  CROP  P23 P23_c01.jpg scan_box=893,1327,975,1391 size=700x546
2026-12-02 11:43:07 UTC  CROP  P24 P24_c01.jpg scan_box=969,1326,1128,1413 size=700x383
2026-12-02 11:43:07 UTC  CROP  P25 P25_c01.jpg scan_box=1175,1311,1403,1415 size=700x319
2026-12-02 11:43:51 UTC  CROP  P27 P27_c01.jpg scan_box=559,1425,626,1477 size=700x543 on=G06
2026-12-02 11:43:52 UTC  CROP  P28 P28_c01.jpg scan_box=617,1409,709,1500 size=700x692
2026-12-02 11:43:52 UTC  CROP  P29 P29_c01.jpg scan_box=157,1458,362,1631 size=700x591
2026-12-02 11:43:52 UTC  CROP  P32 P32_c01.jpg scan_box=1006,1648,1198,1777 size=700x470
2026-12-02 11:43:52 UTC  CROP  P33 P33_c01.jpg scan_box=1328,1647,1423,1737 size=700x663
2026-12-02 11:43:53 UTC  CROP  P35 P35_c01.jpg scan_box=891,1772,1001,1825 size=700x337
2026-12-02 11:43:53 UTC  CROP  P36 P36_c01.jpg scan_box=1266,1771,1326,1838 size=627x700
2026-12-02 11:43:53 UTC  CROP  P37 P37_c01.jpg scan_box=809,1847,995,1907 size=700x226
2026-12-02 11:43:53 UTC  CROP  P38 P38_c01.jpg scan_box=1051,1845,1368,1913 size=700x150
2026-12-02 11:43:54 UTC  CROP  P40 P40_c01.jpg scan_box=634,1895,714,1972 size=700x674
2026-12-02 11:43:54 UTC  CROP  P41 P41_c01.jpg scan_box=863,1897,1030,1992 size=700x398
2026-12-02 11:43:54 UTC  CROP  P42 P42_c01.jpg scan_box=1047,1929,1129,1981 size=700x444
2026-12-02 11:43:54 UTC  CROP  P43 P43_c01.jpg scan_box=961,2186,1648,2350 size=700x167 on=page.jpg
2026-12-02 11:45:36 UTC  READINGS  places=28 letters=55 seen_sha256=b4637613db6d885abb5d9d5537537dddad54438d81b594985db6246405dcf7af
2026-12-02 11:48:18 UTC  CROP  P18 P18_c03.jpg scan_box=846,1178,996,1251 size=700x341
2026-12-02 11:48:18 UTC  CROP  P32 P32_c02.jpg scan_box=682,1660,843,1727 size=700x291
2026-12-02 11:49:25 UTC  CROP  X01 X01_c01.jpg scan_box=179,1282,343,1338 size=700x239 on=G05
2026-12-02 11:49:25 UTC  CROP  X02 X02_c01.jpg scan_box=523,1512,696,1585 size=700x295 on=G06
2026-12-02 11:51:18 UTC  APPLY  places=28 changed=14 page_sha256=327e2e4e238eb1819ec6cdff0e4f1791bf9745366cd1a3eaa902d46999c259fc answers_sha256=38bad8412188a8914ddac75d654d89edc7d71e7b09329fdcda7fddb308163b70 unknown_commands=0
2026-12-02 11:51:18 UTC  DONE  all conditions hold
2026-12-02 12:17:29 UTC  DONE  all conditions hold
```
