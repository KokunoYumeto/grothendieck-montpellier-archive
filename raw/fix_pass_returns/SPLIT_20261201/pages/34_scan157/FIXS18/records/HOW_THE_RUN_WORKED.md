# How the run worked: FIXS18_34_157

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS18_34_157

Page: cote 34, scan 157. Written by tools/done.py from out/progress.log, 2026-12-01 11:08:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 4 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:59:25 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=24
2026-12-01 11:00:16 UTC  CROP  P01 P01_c01.jpg scan_box=529,27,1229,130 size=700x103
2026-12-01 11:00:21 UTC  CROP  P02 P02_c01.jpg scan_box=1230,74,1420,132 size=700x214
2026-12-01 11:00:28 UTC  CROP  P03 P03_c01.jpg scan_box=428,190,596,250 size=700x250
2026-12-01 11:00:31 UTC  CROP  P04 P04_c01.jpg scan_box=707,183,833,246 size=700x350
2026-12-01 11:00:36 UTC  CROP  P05 P05_c01.jpg scan_box=358,311,516,379 size=700x301
2026-12-01 11:00:41 UTC  CROP  P05 P05_c02.jpg scan_box=570,291,801,381 size=700x273
2026-12-01 11:00:44 UTC  CROP  P05 P05_c03.jpg scan_box=1015,285,1508,369 size=700x119
2026-12-01 11:00:48 UTC  CROP  P06 P06_c01.jpg scan_box=844,499,905,548 size=700x562
2026-12-01 11:00:51 UTC  CROP  P07 P07_c01.jpg scan_box=1203,482,1296,538 size=700x422
2026-12-01 11:00:54 UTC  CROP  P08 P08_c01.jpg scan_box=768,553,1346,655 size=700x124
2026-12-01 11:00:57 UTC  CROP  P08 P08_c02.jpg scan_box=1323,542,1633,605 size=700x142
2026-12-01 11:01:00 UTC  CROP  P08 P08_c03.jpg scan_box=305,642,849,712 size=700x90
2026-12-01 11:01:04 UTC  CROP  P08 P08_c04.jpg scan_box=842,622,1367,681 size=700x79
2026-12-01 11:01:09 UTC  CROP  P09 P09_c01.jpg scan_box=581,747,770,825 size=700x289
2026-12-01 11:01:20 UTC  CROP  P11 P11_c01.jpg scan_box=603,906,1180,980 size=700x90
2026-12-01 11:01:27 UTC  CROP  P12 P12_c01.jpg scan_box=611,1084,833,1146 size=700x195
2026-12-01 11:01:33 UTC  CROP  P12 P12_c02.jpg scan_box=905,1072,1157,1139 size=700x186
2026-12-01 11:01:39 UTC  CROP  P13 P13_c01.jpg scan_box=436,1167,1051,1263 size=700x109
2026-12-01 11:01:50 UTC  CROP  P14 P14_c01.jpg scan_box=1418,1155,1482,1206 size=700x558
2026-12-01 11:01:59 UTC  CROP  P15 P15_c01.jpg scan_box=313,1284,454,1346 size=700x308
2026-12-01 11:02:08 UTC  CROP  P16 P16_c01.jpg scan_box=537,1310,797,1389 size=700x213
2026-12-01 11:02:15 UTC  CROP  P16 P16_c02.jpg scan_box=926,1302,1237,1367 size=700x146
2026-12-01 11:02:21 UTC  CROP  P18 P18_c01.jpg scan_box=1084,1577,1444,1657 size=700x156
2026-12-01 11:02:33 UTC  CROP  P19 P19_c01.jpg scan_box=227,1690,383,1752 size=700x278 on=G04
2026-12-01 11:02:38 UTC  CROP  P20 P20_c01.jpg scan_box=773,1665,956,1743 size=700x298
2026-12-01 11:02:46 UTC  CROP  P21 P21_c01.jpg scan_box=498,1835,845,1902 size=700x135
2026-12-01 11:02:54 UTC  CROP  P21 P21_c02.jpg scan_box=844,1830,993,1900 size=700x329
2026-12-01 11:03:10 UTC  CROP  P22 P22_c01.jpg scan_box=995,1810,1326,1894 size=700x178
2026-12-01 11:03:26 UTC  CROP  P22 P22_c02.jpg scan_box=1037,1709,1311,1814 size=700x268
2026-12-01 11:03:32 UTC  CROP  P22 P22_c03.jpg scan_box=1299,1699,1605,1792 size=700x213
2026-12-01 11:03:39 UTC  CROP  P24 P24_c01.jpg scan_box=882,1928,1547,2031 size=700x108
2026-12-01 11:03:45 UTC  CROP  P24 P24_c02.jpg scan_box=604,2064,1124,2140 size=700x102
2026-12-01 11:03:56 UTC  CROP  P24 P24_c03.jpg scan_box=1209,2059,1510,2130 size=700x165
2026-12-01 11:05:21 UTC  READINGS  places=25 letters=46 seen_sha256=439b544c7368df3607b87dfca04d86a2c677325adc093e947171e0eb9784f84e
2026-12-01 11:06:30 UTC  CROP  P09 P09_c02.jpg scan_box=627,767,700,804 size=700x355
2026-12-01 11:06:33 UTC  CROP  P22 P22_c04.jpg scan_box=328,1835,461,1910 size=700x395
2026-12-01 11:06:35 UTC  CROP  P24 P24_c04.jpg scan_box=320,1992,464,2055 size=700x306
2026-12-01 11:07:35 UTC  APPLY  places=25 changed=14 page_sha256=3a9ae8c5908a37a3d8e30e98437586800b29d3ba266d7d257c6c34bb98509db8 answers_sha256=5ab63b40b3b8b4a12c6df472c6f628db82dc15093d42826a76903cec31aa2a22 unknown_commands=0
2026-12-01 11:08:24 UTC  APPLY  places=25 changed=14 page_sha256=73517d5ed6c970a5f2c71eb047b65dbf984c8143606fcf01f4e793739f3a5d33 answers_sha256=49ca6cba5615123882390752121d4ff9675c0997ef0d3d97750639770729a62e unknown_commands=0
2026-12-01 11:08:28 UTC  DONE  all conditions hold
```
