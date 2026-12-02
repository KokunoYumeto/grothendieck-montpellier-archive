# How the run worked: Q56_01_56_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_01_56_020

Page: cote 56, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 10:19:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:51:15 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=23
2026-12-02 09:53:09 UTC  CROP  P02 P02_c01.jpg scan_box=1425,220,1542,311 size=700x544
2026-12-02 09:53:09 UTC  CROP  P04 P04_c01.jpg scan_box=113,417,684,519 size=700x125
2026-12-02 09:53:09 UTC  CROP  P05 P05_c01.jpg scan_box=588,529,816,644 size=700x353
2026-12-02 09:53:09 UTC  CROP  P05 P05_c02.jpg scan_box=606,633,916,757 size=700x280
2026-12-02 09:53:09 UTC  CROP  P06 P06_c01.jpg scan_box=212,848,531,952 size=700x228
2026-12-02 09:53:09 UTC  CROP  P06 P06_c02.jpg scan_box=584,816,980,885 size=700x122
2026-12-02 09:53:09 UTC  CROP  P07 P07_c01.jpg scan_box=597,869,795,946 size=700x272
2026-12-02 09:53:10 UTC  CROP  P08 P08_c01.jpg scan_box=556,920,941,1014 size=700x171
2026-12-02 09:53:10 UTC  CROP  P09 P09_c01.jpg scan_box=545,870,914,1010 size=700x266
2026-12-02 09:53:10 UTC  CROP  P10 P10_c01.jpg scan_box=105,990,638,1087 size=700x127
2026-12-02 09:53:10 UTC  CROP  P11 P11_c01.jpg scan_box=919,1045,1395,1165 size=700x176
2026-12-02 09:53:10 UTC  CROP  P13 P13_c01.jpg scan_box=16,1149,502,1251 size=700x147
2026-12-02 09:53:10 UTC  CROP  P14 P14_c01.jpg scan_box=671,1143,1372,1246 size=700x103
2026-12-02 09:53:10 UTC  CROP  P15 P15_c01.jpg scan_box=206,1253,765,1383 size=700x163
2026-12-02 09:53:11 UTC  CROP  P15 P15_c02.jpg scan_box=869,1212,1446,1383 size=700x207
2026-12-02 09:53:11 UTC  CROP  P18 P18_c01.jpg scan_box=760,1535,938,1619 size=700x330
2026-12-02 09:53:11 UTC  CROP  P19 P19_c01.jpg scan_box=28,1629,659,1741 size=700x124
2026-12-02 09:53:11 UTC  CROP  P19 P19_c02.jpg scan_box=802,1595,1532,1712 size=700x112
2026-12-02 09:53:11 UTC  CROP  P20 P20_c01.jpg scan_box=117,1828,346,1912 size=700x257
2026-12-02 09:53:11 UTC  CROP  P21 P21_c01.jpg scan_box=343,1824,473,1901 size=700x415
2026-12-02 09:53:12 UTC  CROP  P22 P22_c01.jpg scan_box=889,1768,1194,1854 size=700x197
2026-12-02 09:53:12 UTC  CROP  P24 P24_c01.jpg scan_box=419,1879,932,1990 size=700x151
2026-12-02 09:53:12 UTC  CROP  P24 P24_c02.jpg scan_box=1047,1875,1445,1967 size=700x162
2026-12-02 09:53:12 UTC  CROP  P29 P29_c01.jpg scan_box=1077,495,1666,679 size=700x219 on=G01
2026-12-02 09:53:12 UTC  CROP  P30 P30_c01.jpg scan_box=1201,654,1673,791 size=700x203 on=G01
2026-12-02 09:53:12 UTC  CROP  P31 P31_c01.jpg scan_box=1018,816,1539,958 size=700x191 on=G02
2026-12-02 09:53:12 UTC  CROP  P31 P31_c02.jpg scan_box=8,645,253,1002 size=480x700 on=G02
2026-12-02 09:53:13 UTC  CROP  P33 P33_c01.jpg scan_box=1441,1214,1678,1356 size=700x419 on=G03
2026-12-02 09:53:13 UTC  CROP  P34 P34_c01.jpg scan_box=844,1448,1558,1594 size=700x143 on=G03
2026-12-02 09:54:32 UTC  CROP  P29 P29_c02.jpg scan_box=1432,580,1548,648 size=700x410 on=G01
2026-12-02 09:54:32 UTC  CROP  P31 P31_c03.jpg scan_box=1132,883,1291,958 size=700x330 on=G02
2026-12-02 09:55:36 UTC  READINGS  places=25 letters=48 seen_sha256=8270ca7c26e00e4a510eb088027e7af9096c5d4d5612b0219a025a05056609d0
2026-12-02 09:57:51 UTC  CROP  P13 P13_c02.jpg scan_box=479,1080,945,1158 size=700x117
2026-12-02 09:57:52 UTC  CROP  X01 X01_c01.jpg scan_box=622,871,914,939 size=700x163 on=G02
2026-12-02 09:57:52 UTC  CROP  X02 X02_c01.jpg scan_box=829,986,1103,1060 size=700x189 on=G02
2026-12-02 09:57:52 UTC  CROP  X03 X03_c01.jpg scan_box=938,1054,1360,1173 size=700x197 on=G02
2026-12-02 10:00:45 UTC  APPLY  places=25 changed=14 page_sha256=b6688f09c930044e16f977c542a09de048c138d22b527f406272f70ee0800d11 answers_sha256=71c0afcfde7481567c941b50e9e39a278eeba3ae12aea03a9c90e96b9165670a unknown_commands=0
2026-12-02 10:00:45 UTC  DONE  all conditions hold
2026-12-02 10:19:07 UTC  DONE  all conditions hold
```
