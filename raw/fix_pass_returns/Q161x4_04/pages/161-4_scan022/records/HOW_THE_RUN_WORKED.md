# How the run worked: Q161x4_04_161-4_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_04_161-4_022

Page: cote 161-4, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:33 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=32
2026-12-02 08:37:26 UTC  CROP  P02 P02_c01.jpg scan_box=1263,366,1714,416 size=700x78
2026-12-02 08:37:26 UTC  CROP  P03 P03_c01.jpg scan_box=219,575,748,660 size=700x112
2026-12-02 08:37:26 UTC  CROP  P03 P03_c02.jpg scan_box=725,574,1285,660 size=700x108
2026-12-02 08:37:26 UTC  CROP  P06 P06_c01.jpg scan_box=977,728,1220,786 size=700x167
2026-12-02 08:37:26 UTC  CROP  P07 P07_c01.jpg scan_box=1257,776,1384,842 size=700x364
2026-12-02 08:37:27 UTC  CROP  P08 P08_c01.jpg scan_box=1423,779,1605,853 size=700x285
2026-12-02 08:37:27 UTC  CROP  P09 P09_c01.jpg scan_box=316,780,658,860 size=700x164
2026-12-02 08:37:27 UTC  CROP  P09 P09_c02.jpg scan_box=318,842,717,916 size=700x130
2026-12-02 08:37:27 UTC  CROP  P09 P09_c03.jpg scan_box=323,912,716,1006 size=700x167
2026-12-02 08:37:27 UTC  CROP  P10 P10_c01.jpg scan_box=367,1009,413,1098 size=362x700
2026-12-02 08:37:28 UTC  CROP  P11 P11_c01.jpg scan_box=381,1102,427,1174 size=447x700
2026-12-02 08:37:28 UTC  CROP  P14 P14_c01.jpg scan_box=838,1208,920,1249 size=700x350
2026-12-02 08:37:28 UTC  CROP  P15 P15_c01.jpg scan_box=488,1344,628,1431 size=700x435
2026-12-02 08:37:28 UTC  CROP  P15 P15_c02.jpg scan_box=685,1354,901,1494 size=700x454
2026-12-02 08:37:29 UTC  CROP  P16 P16_c01.jpg scan_box=216,1510,874,1590 size=700x85
2026-12-02 08:37:29 UTC  CROP  P17 P17_c01.jpg scan_box=881,1510,1221,1587 size=700x159
2026-12-02 08:37:29 UTC  CROP  P18 P18_c01.jpg scan_box=1167,1575,1340,1638 size=700x255
2026-12-02 08:37:29 UTC  CROP  P19 P19_c01.jpg scan_box=340,1635,518,1836 size=620x700
2026-12-02 08:37:29 UTC  CROP  P20 P20_c01.jpg scan_box=563,1621,829,1831 size=700x553
2026-12-02 08:37:30 UTC  CROP  P21 P21_c01.jpg scan_box=856,1664,1210,1754 size=700x178
2026-12-02 08:37:30 UTC  CROP  P22 P22_c01.jpg scan_box=534,1834,793,2010 size=700x476
2026-12-02 08:37:30 UTC  CROP  P23 P23_c01.jpg scan_box=1391,1785,1639,1853 size=700x192
2026-12-02 08:37:30 UTC  CROP  P24 P24_c01.jpg scan_box=990,1846,1225,1894 size=700x143
2026-12-02 08:37:30 UTC  CROP  P25 P25_c01.jpg scan_box=1214,1847,1508,1899 size=700x124
2026-12-02 08:37:31 UTC  CROP  P26 P26_c01.jpg scan_box=972,1893,1169,1949 size=700x199
2026-12-02 08:37:31 UTC  CROP  P27 P27_c01.jpg scan_box=1447,1899,1540,1951 size=700x391
2026-12-02 08:37:31 UTC  CROP  P29 P29_c01.jpg scan_box=304,2043,852,2137 size=700x120 on=G07
2026-12-02 08:37:31 UTC  CROP  P30 P30_c01.jpg scan_box=958,2034,1266,2140 size=700x241 on=G07
2026-12-02 08:37:31 UTC  CROP  P31 P31_c01.jpg scan_box=1271,2060,1511,2132 size=700x210 on=G07
2026-12-02 08:37:31 UTC  CROP  P32 P32_c01.jpg scan_box=662,2154,943,2206 size=700x130
2026-12-02 08:37:32 UTC  CROP  P33 P33_c01.jpg scan_box=22,1588,251,1781 size=700x590 on=G06
2026-12-02 08:37:32 UTC  CROP  P33 P33_c02.jpg scan_box=8,1688,377,2090 size=643x700 on=G06
2026-12-02 08:39:22 UTC  READINGS  places=27 letters=54 seen_sha256=d8d87ba2f02591fef052f7a5b8e3b643c4cfedffb45376857fc74ee1a47b055c
2026-12-02 08:41:20 UTC  CROP  P19 P19_c02.jpg scan_box=7,1682,315,2034 size=612x700 on=G06
2026-12-02 08:41:20 UTC  CROP  P23 P23_c02.jpg scan_box=1255,1782,1463,1838 size=700x188
2026-12-02 08:41:20 UTC  CROP  X01 X01_c01.jpg scan_box=765,1250,968,1330 size=700x276 on=G05
2026-12-02 08:43:47 UTC  APPLY  places=27 changed=10 page_sha256=7f1bd806a1d572638f22643d43123e0d81aa1bc16415409a8df3a83b12ed1635 answers_sha256=045eb252d27e3c204836715f84c015c08b9f73e4539a71287393d6012bd0c141 unknown_commands=0
2026-12-02 08:43:47 UTC  DONE  all conditions hold
2026-12-02 09:01:40 UTC  DONE  all conditions hold
```
