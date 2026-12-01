# How the run worked: FIXS06_34_022

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS06_34_022

Page: cote 34, scan 22. Written by tools/done.py from out/progress.log, 2026-12-01 11:09:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 5 |
| PLAIN | 1 |
| SKELETON | 6 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 22 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:35:58 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=0
2026-12-01 10:36:49 UTC  CROP  P02 P02_c01.jpg scan_box=1160,472,1301,502 size=700x149
2026-12-01 10:36:50 UTC  CROP  P04 P04_c01.jpg scan_box=432,613,574,656 size=700x212
2026-12-01 10:36:50 UTC  CROP  P06 P06_c01.jpg scan_box=1231,681,1617,771 size=700x163
2026-12-01 10:36:50 UTC  CROP  P07 P07_c01.jpg scan_box=812,773,1152,857 size=700x173
2026-12-01 10:36:50 UTC  CROP  P09 P09_c01.jpg scan_box=261,1064,531,1130 size=700x171
2026-12-01 10:36:51 UTC  CROP  P10 P10_c01.jpg scan_box=954,1008,1164,1113 size=700x350
2026-12-01 10:36:51 UTC  CROP  P11 P11_c01.jpg scan_box=673,1139,855,1223 size=700x323 on=G04
2026-12-01 10:36:51 UTC  CROP  P12 P12_c01.jpg scan_box=847,1109,1130,1221 size=700x277
2026-12-01 10:36:51 UTC  CROP  P13 P13_c01.jpg scan_box=631,1184,838,1311 size=700x429
2026-12-01 10:36:52 UTC  CROP  P15 P15_c01.jpg scan_box=288,1421,374,1497 size=700x619
2026-12-01 10:36:52 UTC  CROP  P16 P16_c01.jpg scan_box=929,1491,1378,1590 size=700x154
2026-12-01 10:36:52 UTC  CROP  P17 P17_c01.jpg scan_box=1095,1522,1365,1609 size=700x226
2026-12-01 10:36:53 UTC  CROP  P18 P18_c01.jpg scan_box=1173,1408,1669,1578 size=700x240
2026-12-01 10:36:53 UTC  CROP  P19 P19_c01.jpg scan_box=396,1608,967,1702 size=700x115
2026-12-01 10:36:53 UTC  CROP  P20 P20_c01.jpg scan_box=1049,1586,1265,1670 size=700x272
2026-12-01 10:36:54 UTC  CROP  P21 P21_c01.jpg scan_box=632,1679,712,1754 size=700x656
2026-12-01 10:36:54 UTC  CROP  P22 P22_c01.jpg scan_box=16,1572,274,1805 size=700x632
2026-12-01 10:36:54 UTC  CROP  P23 P23_c01.jpg scan_box=17,1675,130,1815 size=565x700
2026-12-01 10:36:55 UTC  CROP  P24 P24_c01.jpg scan_box=120,1575,218,1680 size=653x700
2026-12-01 10:36:56 UTC  CROP  P25 P25_c01.jpg scan_box=157,1609,275,1721 size=700x664
2026-12-01 10:36:56 UTC  CROP  P26 P26_c01.jpg scan_box=294,1776,369,1846 size=700x653
2026-12-01 10:36:56 UTC  CROP  P29 P29_c01.jpg scan_box=883,1944,1341,2017 size=700x112
2026-12-01 10:36:57 UTC  CROP  P30 P30_c01.jpg scan_box=300,2028,475,2103 size=700x300
2026-12-01 10:36:57 UTC  CROP  P31 P31_c01.jpg scan_box=1118,2013,1392,2104 size=700x232
2026-12-01 10:36:58 UTC  CROP  P32 P32_c01.jpg scan_box=1462,2044,1550,2103 size=700x469
2026-12-01 10:37:05 UTC  CROP  P01 P01_c01.jpg scan_box=672,56,828,148 size=700x413 on=page.jpg
2026-12-01 10:37:06 UTC  CROP  P34 P34_c01.jpg scan_box=11,1032,281,1195 size=700x423 on=page.jpg
2026-12-01 10:37:06 UTC  CROP  P34 P34_c02.jpg scan_box=11,1165,281,1408 size=700x630 on=page.jpg
2026-12-01 10:38:23 UTC  READINGS  places=34 letters=66 seen_sha256=721f20ebd5133410d19e52239edecc88c056c87ce9241d77364c22b0dc1f228e
2026-12-01 10:39:14 UTC  CROP  P01 P01_c02.jpg scan_box=516,34,851,152 size=700x247 on=page.jpg
2026-12-01 10:39:14 UTC  CROP  P02 P02_c02.jpg scan_box=1059,387,1390,509 size=700x258 on=page.jpg
2026-12-01 10:39:15 UTC  CROP  P34 P34_c03.jpg scan_box=11,1085,338,1226 size=700x302 on=page.jpg
2026-12-01 10:39:15 UTC  CROP  P34 P34_c04.jpg scan_box=174,1165,334,1313 size=700x648 on=page.jpg
2026-12-01 10:40:31 UTC  APPLY  places=34 changed=9 page_sha256=8fab82e9fe19922c875bcf733a17f8b4aa2ebe294391ca03f7376ba4bc711a09 answers_sha256=1af2336129b27dca0dceb6e006cbb9e465cf2d60a89ad2f294c5ff8311379cc1 unknown_commands=0
2026-12-01 10:40:32 UTC  DONE  all conditions hold
2026-12-01 10:41:03 UTC  CROP  P22 P22_c02.jpg scan_box=32,1628,66,1666 size=626x700
2026-12-01 10:41:03 UTC  CROP  P23 P23_c02.jpg scan_box=184,1578,215,1611 size=658x700
2026-12-01 10:41:04 UTC  CROP  P24 P24_c02.jpg scan_box=78,1669,110,1707 size=589x700
2026-12-01 10:41:04 UTC  CROP  P25 P25_c02.jpg scan_box=181,1660,217,1695 size=700x681
2026-12-01 10:41:29 UTC  APPLY  places=34 changed=10 page_sha256=7686d2b73b33ca3a6b51c13cff4c909bf1311148e8cefd43e1bf3f78c3a46d7e answers_sha256=341c5442cfd1268c967c6c07eea383956d4ec718af7970463405fad2504ce97e unknown_commands=0
2026-12-01 10:41:32 UTC  DONE  all conditions hold
2026-12-01 11:09:19 UTC  APPLY  places=34 changed=10 page_sha256=cf03127d6af7a29638ab6b1c421df60a3bd83a95432e7d34b686bc6bb7faf0c3 answers_sha256=b69e6ffeac627077b764a329b775b8e243abf0074a6a992ed76add517e48a090 unknown_commands=0
2026-12-01 11:09:20 UTC  DONE  all conditions hold
```
