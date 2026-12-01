# How the run worked: FIXB01_70_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB01_70_012

Page: cote 70, scan 12. Written by tools/done.py from out/progress.log, 2026-12-01 11:36:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:27:12 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=0
2026-12-01 11:27:42 UTC  CROP  P01 P01_c01.jpg scan_box=212,23,796,232 size=700x251 on=page.jpg
2026-12-01 11:27:43 UTC  CROP  P01 P01_c02.jpg scan_box=436,179,1021,272 size=700x111 on=page.jpg
2026-12-01 11:27:43 UTC  CROP  P01 P01_c03.jpg scan_box=1028,175,1565,276 size=700x132 on=page.jpg
2026-12-01 11:27:44 UTC  CROP  P02 P02_c01.jpg scan_box=234,308,860,431 size=700x138 on=G03
2026-12-01 11:27:44 UTC  CROP  P02 P02_c02.jpg scan_box=952,311,1522,442 size=700x161 on=G03
2026-12-01 11:27:45 UTC  CROP  P02 P02_c03.jpg scan_box=956,399,1673,527 size=700x125 on=page.jpg
2026-12-01 11:27:45 UTC  CROP  P03 P03_c01.jpg scan_box=260,519,1081,687 size=700x143 on=page.jpg
2026-12-01 11:27:59 UTC  CROP  P03 P03_c02.jpg scan_box=460,587,748,707 size=700x292 on=page.jpg
2026-12-01 11:28:00 UTC  CROP  P04 P04_c01.jpg scan_box=208,635,440,891 size=634x700 on=page.jpg
2026-12-01 11:28:00 UTC  CROP  P04 P04_c02.jpg scan_box=428,699,973,823 size=700x159 on=page.jpg
2026-12-01 11:28:01 UTC  CROP  P04 P04_c03.jpg scan_box=1244,547,1429,675 size=700x484 on=page.jpg
2026-12-01 11:28:01 UTC  CROP  P05 P05_c01.jpg scan_box=244,870,768,1067 size=700x263 on=page.jpg
2026-12-01 11:28:02 UTC  CROP  P05 P05_c02.jpg scan_box=516,958,1149,1055 size=700x107 on=page.jpg
2026-12-01 11:28:02 UTC  CROP  P05 P05_c03.jpg scan_box=508,1062,796,1159 size=700x236 on=page.jpg
2026-12-01 11:28:18 UTC  CROP  P05 P05_c04.jpg scan_box=520,1138,1189,1270 size=700x138 on=page.jpg
2026-12-01 11:28:18 UTC  CROP  P05 P05_c05.jpg scan_box=1100,1094,1677,1270 size=700x214 on=page.jpg
2026-12-01 11:28:19 UTC  CROP  P05 P05_c06.jpg scan_box=500,1258,1477,1390 size=700x95 on=page.jpg
2026-12-01 11:28:19 UTC  CROP  P06 P06_c01.jpg scan_box=396,1402,1017,1630 size=700x257 on=page.jpg
2026-12-01 11:28:20 UTC  CROP  P07 P07_c01.jpg scan_box=581,1704,942,1896 size=700x372
2026-12-01 11:28:20 UTC  CROP  P07 P07_c02.jpg scan_box=680,1883,1151,1987 size=700x155
2026-12-01 11:28:21 UTC  CROP  P07 P07_c03.jpg scan_box=774,1970,1093,2055 size=700x187
2026-12-01 11:28:21 UTC  CROP  P08 P08_c01.jpg scan_box=244,2057,1117,2233 size=700x141 on=page.jpg
2026-12-01 11:28:34 UTC  CROP  P08 P08_c02.jpg scan_box=360,2093,1117,2249 size=700x144 on=page.jpg
2026-12-01 11:28:35 UTC  CROP  P09 P09_c01.jpg scan_box=284,2229,1041,2357 size=700x118 on=page.jpg
2026-12-01 11:28:35 UTC  CROP  P09 P09_c02.jpg scan_box=964,2217,1653,2357 size=700x142 on=page.jpg
2026-12-01 11:28:36 UTC  CROP  P10 P10_c01.jpg scan_box=1440,2149,1669,2281 size=700x403 on=page.jpg
2026-12-01 11:28:36 UTC  CROP  P10 P10_c02.jpg scan_box=212,2033,388,2177 size=700x573 on=page.jpg
2026-12-01 11:28:37 UTC  CROP  P06 P06_c02.jpg scan_box=512,1498,792,1626 size=700x320 on=page.jpg
2026-12-01 11:28:37 UTC  CROP  P07 P07_c04.jpg scan_box=717,1786,897,1841 size=700x214 on=G06
2026-12-01 11:28:37 UTC  CROP  P05 P05_c07.jpg scan_box=524,946,776,1019 size=700x203 on=page.jpg
2026-12-01 11:29:41 UTC  READINGS  places=10 letters=19 seen_sha256=5253e3b6c3ee4c29ede96ad95d9a29c7affc1c2a6c8485b7208f9bb52851f356
2026-12-01 11:30:48 UTC  APPLY  places=10 changed=7 page_sha256=476ab870ea8d5d08d20840b6047bbf9c03b7237e7d480720123063cd709273d0 answers_sha256=40308d5e33bbb92c149f90f4bfe1e56c3031fcb46e564553087c7d334f4c858e unknown_commands=0
2026-12-01 11:31:08 UTC  DONE  all conditions hold
2026-12-01 11:36:39 UTC  DONE  all conditions hold
```
