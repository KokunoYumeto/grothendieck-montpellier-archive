# How the run worked: Q44_01_44_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q44_01_44_004

Page: cote 44, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 7 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:29 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=34
2026-12-02 12:43:32 UTC  CROP  P01 P01_c01.jpg scan_box=254,104,916,202 size=700x104
2026-12-02 12:43:32 UTC  CROP  P03 P03_c01.jpg scan_box=251,329,415,395 size=700x282
2026-12-02 12:43:33 UTC  CROP  P05 P05_c01.jpg scan_box=1388,287,1667,357 size=700x176
2026-12-02 12:43:33 UTC  CROP  P06 P06_c01.jpg scan_box=176,451,427,553 size=700x284
2026-12-02 12:43:33 UTC  CROP  P06 P06_c02.jpg scan_box=536,449,743,540 size=700x308
2026-12-02 12:43:33 UTC  CROP  P07 P07_c01.jpg scan_box=1432,405,1640,493 size=700x296
2026-12-02 12:43:34 UTC  CROP  P08 P08_c01.jpg scan_box=1296,494,1628,619 size=700x264
2026-12-02 12:43:34 UTC  CROP  P10 P10_c01.jpg scan_box=515,694,803,775 size=700x197
2026-12-02 12:43:34 UTC  CROP  P11 P11_c01.jpg scan_box=1074,646,1566,767 size=700x172
2026-12-02 12:43:34 UTC  CROP  P12 P12_c01.jpg scan_box=443,789,875,897 size=700x175
2026-12-02 12:43:35 UTC  CROP  P13 P13_c01.jpg scan_box=1313,773,1421,882 size=694x700
2026-12-02 12:43:35 UTC  CROP  P13 P13_c02.jpg scan_box=1545,792,1655,896 size=700x662
2026-12-02 12:43:35 UTC  CROP  P14 P14_c01.jpg scan_box=501,935,843,1020 size=700x174
2026-12-02 12:43:35 UTC  CROP  P16 P16_c01.jpg scan_box=778,1017,1110,1119 size=700x215
2026-12-02 12:43:35 UTC  CROP  P17 P17_c01.jpg scan_box=1332,1022,1453,1100 size=700x451
2026-12-02 12:43:36 UTC  CROP  P18 P18_c01.jpg scan_box=1513,1017,1664,1130 size=700x524
2026-12-02 12:43:36 UTC  CROP  P19 P19_c01.jpg scan_box=387,1173,631,1236 size=700x181
2026-12-02 12:43:36 UTC  CROP  P20 P20_c01.jpg scan_box=1098,1139,1370,1220 size=700x208
2026-12-02 12:44:42 UTC  CROP  P22 P22_c01.jpg scan_box=760,1250,1228,1333 size=700x124
2026-12-02 12:44:42 UTC  CROP  P23 P23_c01.jpg scan_box=630,1365,847,1443 size=700x252
2026-12-02 12:44:42 UTC  CROP  P23 P23_c02.jpg scan_box=923,1338,1235,1439 size=700x227
2026-12-02 12:44:42 UTC  CROP  P24 P24_c01.jpg scan_box=282,1487,585,1613 size=700x291
2026-12-02 12:44:43 UTC  CROP  P25 P25_c01.jpg scan_box=441,1604,628,1668 size=700x240
2026-12-02 12:44:43 UTC  CROP  P26 P26_c01.jpg scan_box=676,1581,999,1663 size=700x178
2026-12-02 12:44:43 UTC  CROP  P27 P27_c01.jpg scan_box=1085,1588,1180,1654 size=700x486
2026-12-02 12:44:43 UTC  CROP  P28 P28_c01.jpg scan_box=1389,1576,1642,1655 size=700x219
2026-12-02 12:44:43 UTC  CROP  P31 P31_c01.jpg scan_box=977,1729,1532,1861 size=700x166
2026-12-02 12:44:44 UTC  CROP  P31 P31_c02.jpg scan_box=775,1954,1552,2036 size=700x74
2026-12-02 12:44:44 UTC  CROP  P32 P32_c01.jpg scan_box=688,2021,774,2084 size=700x513
2026-12-02 12:44:44 UTC  CROP  P33 P33_c01.jpg scan_box=1047,2021,1390,2097 size=700x155
2026-12-02 12:44:44 UTC  CROP  P34 P34_c01.jpg scan_box=301,2064,616,2146 size=700x182
2026-12-02 12:44:45 UTC  CROP  P36 P36_c01.jpg scan_box=24,1188,264,1467 size=602x700
2026-12-02 12:44:45 UTC  CROP  P37 P37_c01.jpg scan_box=1180,1181,1673,1523 size=700x486 on=G03
2026-12-02 12:44:45 UTC  CROP  P38 P38_c01.jpg scan_box=32,1730,280,1892 size=700x457 on=G05
2026-12-02 12:45:52 UTC  CROP  P31 P31_c03.jpg scan_box=613,1861,1094,1946 size=700x124
2026-12-02 12:45:52 UTC  CROP  P36 P36_c02.jpg scan_box=7,1388,303,1696 size=673x700 on=page.jpg
2026-12-02 12:46:51 UTC  READINGS  places=33 letters=63 seen_sha256=701b5c31ecf89fc3a96d229bdb03591071e0a8d08d7aa0c58b5bee7d5f89c0d7
2026-12-02 12:50:15 UTC  CROP  P37 P37_c02.jpg scan_box=1306,1372,1437,1447 size=700x401 on=G03
2026-12-02 12:52:40 UTC  APPLY  places=33 changed=17 page_sha256=636847e3321f8dd7ea0d5567c35a49273713cecc842a8306337e52abea2956d0 answers_sha256=68221e953669f4a62c3cd35a43abb14381c5e33c54a8474557f9057ad23705e3 unknown_commands=1
2026-12-02 12:52:40 UTC  DONE  all conditions hold
2026-12-02 12:54:04 UTC  APPLY  places=33 changed=17 page_sha256=4cb8994006cfbb3b429c2f5bcdd83f4b39d917cdbaf02842194988bbb98ce6c4 answers_sha256=c38794fbf9b88b26a3cee71a855a1c912764811b52e217a7d878b21bfa36fd19 unknown_commands=0
2026-12-02 12:54:04 UTC  DONE  all conditions hold
2026-12-02 13:03:45 UTC  APPLY  places=33 changed=17 page_sha256=4cb8994006cfbb3b429c2f5bcdd83f4b39d917cdbaf02842194988bbb98ce6c4 answers_sha256=78390214140f3a132c642dccf8127444533bece024b674ee85dd7b4700ca9edc unknown_commands=0
2026-12-02 13:03:46 UTC  DONE  all conditions hold
2026-12-02 13:04:48 UTC  DONE  all conditions hold
```
