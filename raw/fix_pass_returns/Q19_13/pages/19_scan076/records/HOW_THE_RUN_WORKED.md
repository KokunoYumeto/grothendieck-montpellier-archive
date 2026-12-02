# How the run worked: Q19_13_19_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_13_19_076

Page: cote 19, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 8 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 29 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 16 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:57:06 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=36
2026-12-02 08:58:12 UTC  CROP  P02 P02_c01.jpg scan_box=483,40,643,110 size=700x306
2026-12-02 08:58:12 UTC  CROP  P03 P03_c01.jpg scan_box=777,84,831,136 size=700x674
2026-12-02 08:58:13 UTC  CROP  P04 P04_c01.jpg scan_box=855,80,1208,146 size=700x131
2026-12-02 08:58:13 UTC  CROP  P05 P05_c01.jpg scan_box=420,219,1013,290 size=700x84
2026-12-02 08:58:13 UTC  CROP  P08 P08_c01.jpg scan_box=227,293,781,379 size=700x109
2026-12-02 08:58:13 UTC  CROP  P08 P08_c02.jpg scan_box=796,282,1260,358 size=700x115
2026-12-02 08:58:13 UTC  CROP  P08 P08_c03.jpg scan_box=1302,286,1657,427 size=700x278
2026-12-02 08:58:14 UTC  CROP  P09 P09_c01.jpg scan_box=177,531,370,621 size=700x326
2026-12-02 08:58:14 UTC  CROP  P10 P10_c01.jpg scan_box=368,551,563,638 size=700x312
2026-12-02 08:58:14 UTC  CROP  P12 P12_c01.jpg scan_box=949,688,1063,777 size=700x546
2026-12-02 08:58:14 UTC  CROP  P13 P13_c01.jpg scan_box=222,816,514,927 size=700x266
2026-12-02 08:58:14 UTC  CROP  P14 P14_c01.jpg scan_box=1022,764,1331,854 size=700x204
2026-12-02 08:58:14 UTC  CROP  P15 P15_c01.jpg scan_box=977,893,1061,973 size=700x667
2026-12-02 08:58:14 UTC  CROP  P16 P16_c01.jpg scan_box=1411,847,1626,944 size=700x316
2026-12-02 08:58:15 UTC  CROP  P17 P17_c01.jpg scan_box=401,1129,903,1233 size=700x145
2026-12-02 08:58:15 UTC  CROP  P18 P18_c01.jpg scan_box=1005,1197,1219,1286 size=700x291
2026-12-02 08:58:15 UTC  CROP  P19 P19_c01.jpg scan_box=523,1340,701,1413 size=700x287
2026-12-02 08:58:15 UTC  CROP  P20 P20_c01.jpg scan_box=1168,1235,1536,1335 size=700x190
2026-12-02 08:58:15 UTC  CROP  P21 P21_c01.jpg scan_box=526,1414,765,1492 size=700x228
2026-12-02 08:58:16 UTC  CROP  P22 P22_c01.jpg scan_box=233,1576,351,1645 size=700x409
2026-12-02 08:58:16 UTC  CROP  P23 P23_c01.jpg scan_box=371,1560,565,1627 size=700x242
2026-12-02 08:58:16 UTC  CROP  P24 P24_c01.jpg scan_box=1158,1476,1616,1553 size=700x118
2026-12-02 08:58:16 UTC  CROP  P25 P25_c01.jpg scan_box=452,1632,518,1701 size=670x700
2026-12-02 08:58:16 UTC  CROP  P26 P26_c01.jpg scan_box=580,1626,847,1707 size=700x212
2026-12-02 08:58:16 UTC  CROP  P27 P27_c01.jpg scan_box=618,1743,733,1818 size=700x457
2026-12-02 08:58:16 UTC  CROP  P28 P28_c01.jpg scan_box=881,1681,1125,1772 size=700x261
2026-12-02 08:58:17 UTC  CROP  P29 P29_c01.jpg scan_box=1415,1653,1495,1726 size=700x639
2026-12-02 08:58:17 UTC  CROP  P30 P30_c01.jpg scan_box=244,1875,456,1942 size=700x221
2026-12-02 08:58:17 UTC  CROP  P31 P31_c01.jpg scan_box=752,1865,860,1937 size=700x467
2026-12-02 08:58:17 UTC  CROP  P33 P33_c01.jpg scan_box=1255,1855,1594,1923 size=700x140
2026-12-02 08:58:17 UTC  CROP  P34 P34_c01.jpg scan_box=1083,2018,1222,2061 size=700x217
2026-12-02 08:58:17 UTC  CROP  P35 P35_c01.jpg scan_box=1295,1955,1637,2028 size=700x149
2026-12-02 08:58:17 UTC  CROP  P36 P36_c01.jpg scan_box=1118,2034,1383,2089 size=700x145
2026-12-02 08:59:44 UTC  READINGS  places=33 letters=66 seen_sha256=c047cb929b1c0b0d4dd35213b90eadf9044090c4f3895a18f269d02efc68fead
2026-12-02 09:01:25 UTC  CROP  X01 X01_c01.jpg scan_box=216,971,315,1030 size=700x417 on=G03
2026-12-02 09:01:26 UTC  CROP  P08 P08_c04.jpg scan_box=697,307,803,352 size=700x297
2026-12-02 09:01:26 UTC  CROP  P22 P22_c02.jpg scan_box=1437,1342,1621,1413 size=700x270
2026-12-02 09:01:26 UTC  CROP  P14 P14_c02.jpg scan_box=1022,778,1140,852 size=700x439
2026-12-02 09:01:26 UTC  CROP  P24 P24_c02.jpg scan_box=1277,1474,1390,1547 size=700x452
2026-12-02 09:03:00 UTC  CROP  X02 X02_c01.jpg scan_box=224,763,337,829 size=700x409 on=G03
2026-12-02 09:05:09 UTC  APPLY  places=33 changed=18 page_sha256=83c8b446fb733577cc1255a78687e938dbc74b822b7d8e95bd52868306562664 answers_sha256=3a0bbba881269fa43e7febe57e6ec33e0dc4d7cf93b367f18e29e40419d0193a unknown_commands=0
2026-12-02 09:05:09 UTC  DONE  all conditions hold
2026-12-02 09:07:12 UTC  APPLY  places=33 changed=18 page_sha256=83c8b446fb733577cc1255a78687e938dbc74b822b7d8e95bd52868306562664 answers_sha256=5f028e31d83deffe067312bb85cab3b801829e55e1e575a8305a52f630121df9 unknown_commands=0
2026-12-02 09:07:12 UTC  DONE  all conditions hold
2026-12-02 09:07:13 UTC  DONE  all conditions hold
```
