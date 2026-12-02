# How the run worked: Q101_07_101_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_07_101_041

Page: cote 101, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 9 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 14 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:30:24 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=30
2026-12-02 09:32:58 UTC  CROP  P02 P02_c01.jpg scan_box=1283,53,1531,115 size=700x175
2026-12-02 09:32:59 UTC  CROP  P03 P03_c01.jpg scan_box=315,121,494,179 size=700x227
2026-12-02 09:32:59 UTC  CROP  P04 P04_c01.jpg scan_box=232,160,316,229 size=700x575
2026-12-02 09:32:59 UTC  CROP  P06 P06_c01.jpg scan_box=310,407,642,500 size=700x196
2026-12-02 09:32:59 UTC  CROP  P06 P06_c02.jpg scan_box=634,407,1247,510 size=700x118
2026-12-02 09:32:59 UTC  CROP  P07 P07_c01.jpg scan_box=309,508,619,576 size=700x154
2026-12-02 09:32:59 UTC  CROP  P08 P08_c01.jpg scan_box=931,485,1040,557 size=700x462
2026-12-02 09:33:00 UTC  CROP  P09 P09_c01.jpg scan_box=1016,485,1156,545 size=700x300
2026-12-02 09:33:00 UTC  CROP  P10 P10_c01.jpg scan_box=332,572,955,667 size=700x107
2026-12-02 09:33:00 UTC  CROP  P11 P11_c01.jpg scan_box=384,638,902,703 size=700x88
2026-12-02 09:33:00 UTC  CROP  P12 P12_c01.jpg scan_box=645,649,1296,722 size=700x78
2026-12-02 09:33:00 UTC  CROP  P13 P13_c01.jpg scan_box=393,734,872,817 size=700x121
2026-12-02 09:33:01 UTC  CROP  P15 P15_c01.jpg scan_box=1301,780,1532,838 size=700x176
2026-12-02 09:33:01 UTC  CROP  P16 P16_c01.jpg scan_box=610,810,1234,898 size=700x99
2026-12-02 09:33:01 UTC  CROP  P17 P17_c01.jpg scan_box=1167,839,1512,1091 size=700x511
2026-12-02 09:33:02 UTC  CROP  P17 P17_c02.jpg scan_box=335,910,665,1030 size=700x255
2026-12-02 09:33:02 UTC  CROP  P18 P18_c01.jpg scan_box=354,1072,606,1139 size=700x186
2026-12-02 09:33:02 UTC  CROP  P20 P20_c01.jpg scan_box=367,1130,610,1199 size=700x199
2026-12-02 09:33:02 UTC  CROP  P22 P22_c01.jpg scan_box=1100,1107,1477,1187 size=700x149
2026-12-02 09:33:02 UTC  CROP  P23 P23_c01.jpg scan_box=220,1117,360,1210 size=700x465
2026-12-02 09:33:03 UTC  CROP  P24 P24_c01.jpg scan_box=326,1200,587,1297 size=700x260
2026-12-02 09:33:03 UTC  CROP  P27 P27_c01.jpg scan_box=240,1380,344,1506 size=578x700
2026-12-02 09:33:03 UTC  CROP  P28 P28_c01.jpg scan_box=919,1374,1131,1473 size=700x327
2026-12-02 09:33:03 UTC  CROP  P29 P29_c01.jpg scan_box=1147,1235,1657,1485 size=700x343
2026-12-02 09:33:03 UTC  CROP  P30 P30_c01.jpg scan_box=817,1551,1334,1674 size=700x167
2026-12-02 09:33:03 UTC  CROP  X01 X01_c01.jpg scan_box=587,1070,793,1133 size=700x214 on=G03
2026-12-02 09:33:03 UTC  CROP  X02 X02_c01.jpg scan_box=589,1124,788,1186 size=700x218 on=G03
2026-12-02 09:34:08 UTC  CROP  P31 P31_c01.jpg scan_box=1301,345,1660,724 size=663x700 on=G02
2026-12-02 09:34:09 UTC  CROP  P32 P32_c01.jpg scan_box=20,1016,260,1547 size=316x700 on=G04
2026-12-02 09:34:09 UTC  CROP  P33 P33_c01.jpg scan_box=1524,1037,1666,1267 size=432x700 on=G04
2026-12-02 09:34:09 UTC  CROP  P34 P34_c01.jpg scan_box=20,1175,492,1726 size=600x700 on=G04
2026-12-02 09:34:09 UTC  CROP  P35 P35_c01.jpg scan_box=1127,1243,1665,1504 size=700x340 on=G04
2026-12-02 09:34:09 UTC  CROP  P36 P36_c01.jpg scan_box=1097,1409,1673,1719 size=700x377 on=G05
2026-12-02 09:34:09 UTC  CROP  P37 P37_c01.jpg scan_box=1136,2027,1623,2142 size=700x165 on=G05
2026-12-02 09:34:10 UTC  CROP  P31 P31_c02.jpg scan_box=1302,148,1465,322 size=656x700 on=G01
2026-12-02 09:37:52 UTC  READINGS  places=30 letters=59 seen_sha256=e5267e3f5fc37c39ef0dca97834f8b7a3c3108ae345993acfa1a66a83e75237d
2026-12-02 09:38:55 UTC  CROP  P33 P33_c02.jpg scan_box=20,1454,405,1770 size=700x575 on=G04
2026-12-02 09:38:55 UTC  CROP  P30 P30_c02.jpg scan_box=456,1924,1038,2033 size=700x131 on=G05
2026-12-02 09:48:57 UTC  APPLY  places=30 changed=16 page_sha256=e1f686d7e862fc91646ce5948f56f2c6bf2904d55f87047e57400695c62ab8fc answers_sha256=4829a8df32c7a57f41d50e93631be11c710c195bb7600e411489d3aab8308e6c unknown_commands=0
2026-12-02 09:48:57 UTC  DONE  all conditions hold
2026-12-02 09:51:46 UTC  APPLY  places=30 changed=16 page_sha256=e1f686d7e862fc91646ce5948f56f2c6bf2904d55f87047e57400695c62ab8fc answers_sha256=0478c4a35c3ae6a0f8240287f3555339f5285f3af8b59bc2767acac7b6e9e3ea unknown_commands=0
2026-12-02 09:51:46 UTC  DONE  all conditions hold
2026-12-02 09:54:50 UTC  DONE  all conditions hold
```
