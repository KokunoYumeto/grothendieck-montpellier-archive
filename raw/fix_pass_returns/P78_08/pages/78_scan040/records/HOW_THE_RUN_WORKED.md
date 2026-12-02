# How the run worked: P78_08_78_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_08_78_040

Page: cote 78, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 08:23:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 24 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:00:33 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=30
2026-12-02 08:01:59 UTC  CROP  P01 P01_c01.jpg scan_box=299,83,398,135 size=700x368
2026-12-02 08:02:00 UTC  CROP  P02 P02_c01.jpg scan_box=1526,19,1626,82 size=700x441
2026-12-02 08:02:00 UTC  CROP  P02 P02_c02.jpg scan_box=1104,13,1409,75 size=700x142
2026-12-02 08:02:00 UTC  CROP  P03 P03_c01.jpg scan_box=1493,86,1603,132 size=700x293
2026-12-02 08:02:00 UTC  CROP  P07 P07_c01.jpg scan_box=1408,151,1647,269 size=700x346
2026-12-02 08:02:00 UTC  CROP  P08 P08_c01.jpg scan_box=1086,287,1214,345 size=700x317
2026-12-02 08:02:00 UTC  CROP  P09 P09_c01.jpg scan_box=327,407,809,471 size=700x93
2026-12-02 08:02:00 UTC  CROP  P11 P11_c01.jpg scan_box=647,342,999,395 size=700x105
2026-12-02 08:02:01 UTC  CROP  P13 P13_c01.jpg scan_box=1072,468,1177,536 size=700x453
2026-12-02 08:02:01 UTC  CROP  P14 P14_c01.jpg scan_box=1416,460,1607,521 size=700x224
2026-12-02 08:02:01 UTC  CROP  P16 P16_c01.jpg scan_box=1054,638,1475,714 size=700x126
2026-12-02 08:02:01 UTC  CROP  P17 P17_c01.jpg scan_box=1312,689,1516,754 size=700x223
2026-12-02 08:02:01 UTC  CROP  P18 P18_c01.jpg scan_box=1064,788,1148,879 size=646x700
2026-12-02 08:02:01 UTC  CROP  P20 P20_c01.jpg scan_box=729,1016,945,1105 size=700x288
2026-12-02 08:02:01 UTC  CROP  P21 P21_c01.jpg scan_box=1418,1004,1539,1083 size=700x457
2026-12-02 08:02:44 UTC  CROP  P22 P22_c01.jpg scan_box=330,1157,558,1230 size=700x224
2026-12-02 08:02:44 UTC  CROP  P23 P23_c01.jpg scan_box=712,1142,909,1229 size=700x309
2026-12-02 08:02:45 UTC  CROP  P24 P24_c01.jpg scan_box=570,1303,1023,1399 size=700x148 on=G04
2026-12-02 08:02:45 UTC  CROP  P24 P24_c02.jpg scan_box=983,1292,1334,1396 size=700x207 on=G04
2026-12-02 08:02:45 UTC  CROP  P24 P24_c03.jpg scan_box=1310,1294,1670,1398 size=700x202 on=G04
2026-12-02 08:02:45 UTC  CROP  P25 P25_c01.jpg scan_box=1007,1353,1323,1427 size=700x164 on=G04
2026-12-02 08:02:45 UTC  CROP  P26 P26_c01.jpg scan_box=310,1661,423,1775 size=694x700
2026-12-02 08:02:45 UTC  CROP  P27 P27_c01.jpg scan_box=488,1625,868,1784 size=700x293
2026-12-02 08:02:46 UTC  CROP  P28 P28_c01.jpg scan_box=1174,1620,1569,1786 size=700x294
2026-12-02 08:02:46 UTC  CROP  P29 P29_c01.jpg scan_box=1064,1937,1577,2059 size=700x166
2026-12-02 08:02:46 UTC  CROP  P30 P30_c01.jpg scan_box=1216,2069,1594,2140 size=700x131
2026-12-02 08:02:46 UTC  CROP  P32 P32_c01.jpg scan_box=55,1019,356,1419 size=527x700 on=page.jpg
2026-12-02 08:02:46 UTC  CROP  P33 P33_c01.jpg scan_box=19,2250,140,2346 size=700x555 on=page.jpg
2026-12-02 08:03:28 UTC  CROP  P02 P02_c03.jpg scan_box=1244,15,1427,73 size=700x222
2026-12-02 08:03:28 UTC  CROP  P24 P24_c04.jpg scan_box=1107,1330,1354,1370 size=700x113 on=G04
2026-12-02 08:04:12 UTC  READINGS  places=28 letters=56 seen_sha256=c77d403a346290d54b983e0cf7d194a64f3e7d34f2ef61c1c6362d7003637ceb
2026-12-02 08:05:28 UTC  CROP  P22 P22_c02.jpg scan_box=445,1138,639,1224 size=700x310
2026-12-02 08:06:49 UTC  APPLY  places=28 changed=2 page_sha256=760ff5f5c89f0d598373853e193bf150e31a351fa517cf25b508361d338bda21 answers_sha256=8b3892bc6f8821ec1d5bd96d620679b806a011fe07519f96f93fabdca7c17c31 unknown_commands=0
2026-12-02 08:06:49 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:07:57 UTC  CROP  P19 P19_c01.jpg scan_box=507,916,651,997 size=700x394
2026-12-02 08:08:39 UTC  APPLY  places=28 changed=2 page_sha256=760ff5f5c89f0d598373853e193bf150e31a351fa517cf25b508361d338bda21 answers_sha256=534c346328a85d309e2a77ddbb134a9952a48b99b91700b4a87dbe2320f7ef79 unknown_commands=0
2026-12-02 08:08:39 UTC  DONE  all conditions hold
2026-12-02 08:23:03 UTC  DONE  all conditions hold
```
