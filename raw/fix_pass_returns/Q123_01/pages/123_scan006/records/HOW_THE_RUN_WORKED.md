# How the run worked: Q123_01_123_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_01_123_006

Page: cote 123, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 11:57:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:51:56 UTC  PLACES  places=19 pictures=5 his=1 placed_by_map=24
2026-12-03 11:52:50 UTC  CROP  P01 P01_c01.jpg scan_box=455,122,648,365 size=556x700
2026-12-03 11:52:50 UTC  CROP  P01 P01_c02.jpg scan_box=671,113,929,360 size=700x670
2026-12-03 11:52:50 UTC  CROP  P02 P02_c01.jpg scan_box=782,368,1019,427 size=700x174
2026-12-03 11:52:51 UTC  CROP  P04 P04_c01.jpg scan_box=1117,237,1366,332 size=700x267
2026-12-03 11:52:51 UTC  CROP  P04 P04_c02.jpg scan_box=1330,212,1616,311 size=700x242
2026-12-03 11:52:51 UTC  CROP  P05 P05_c01.jpg scan_box=199,438,465,503 size=700x171
2026-12-03 11:52:51 UTC  CROP  P06 P06_c01.jpg scan_box=926,492,1211,541 size=700x120
2026-12-03 11:52:51 UTC  CROP  P07 P07_c01.jpg scan_box=981,541,1217,642 size=700x300
2026-12-03 11:52:51 UTC  CROP  P09 P09_c01.jpg scan_box=1064,652,1503,721 size=700x110
2026-12-03 11:52:52 UTC  CROP  P10 P10_c01.jpg scan_box=467,765,786,1061 size=700x650
2026-12-03 11:52:52 UTC  CROP  P10 P10_c02.jpg scan_box=764,797,1031,1046 size=700x653
2026-12-03 11:52:52 UTC  CROP  P13 P13_c01.jpg scan_box=997,1087,1161,1179 size=700x393
2026-12-03 11:52:52 UTC  CROP  P15 P15_c01.jpg scan_box=1198,1168,1637,1244 size=700x121
2026-12-03 11:52:52 UTC  CROP  P17 P17_c01.jpg scan_box=530,1482,1033,1649 size=700x232
2026-12-03 11:52:52 UTC  CROP  P17 P17_c02.jpg scan_box=499,1616,909,1770 size=700x263
2026-12-03 11:52:53 UTC  CROP  P18 P18_c01.jpg scan_box=798,1767,871,1847 size=639x700
2026-12-03 11:52:53 UTC  CROP  P19 P19_c01.jpg scan_box=430,1823,570,1914 size=700x455
2026-12-03 11:52:53 UTC  CROP  P20 P20_c01.jpg scan_box=648,1838,733,1906 size=700x560
2026-12-03 11:52:53 UTC  CROP  P24 P24_c01.jpg scan_box=827,1954,1171,2047 size=700x189
2026-12-03 11:52:53 UTC  CROP  P25 P25_c01.jpg scan_box=13,850,437,1012 size=700x267 on=G03
2026-12-03 11:52:54 UTC  CROP  P25 P25_c02.jpg scan_box=15,994,463,1139 size=700x227 on=G03
2026-12-03 11:52:54 UTC  CROP  P26 P26_c01.jpg scan_box=656,1497,1040,1631 size=700x244 on=G05
2026-12-03 11:54:35 UTC  READINGS  places=19 letters=38 seen_sha256=292975d1f035fa7ce1c2d774a6bb4f1d85976225bcc125fc377bb17b01b4dbcf
2026-12-03 11:55:03 UTC  CROP  P26 P26_c02.jpg scan_box=1111,229,1616,329 size=700x139 on=G01
2026-12-03 11:55:03 UTC  CROP  P25 P25_c03.jpg scan_box=25,956,414,1066 size=700x198 on=G03
2026-12-03 11:55:03 UTC  CROP  P07 P07_c02.jpg scan_box=979,553,1068,633 size=700x629
2026-12-03 11:55:03 UTC  CROP  X01 X01_c01.jpg scan_box=534,644,762,751 size=700x329 on=G02
2026-12-03 11:55:04 UTC  CROP  X02 X02_c01.jpg scan_box=208,1213,281,1300 size=587x700 on=G03
2026-12-03 11:55:04 UTC  CROP  X03 X03_c01.jpg scan_box=430,1380,721,1497 size=700x281 on=G04
2026-12-03 11:55:04 UTC  CROP  X04 X04_c01.jpg scan_box=452,1962,725,2062 size=700x256 on=G05
2026-12-03 11:57:52 UTC  APPLY  places=19 changed=13 page_sha256=62aae8f7487911156e8c7e1c1e2f09f0165ae7a9c0f4c6eb56963466212155cb answers_sha256=7384bb9d62611c13cd7e4cdefe7953deec484752ff983fbb9bd13474e34f8965 unknown_commands=0
2026-12-03 11:57:52 UTC  DONE  all conditions hold
```
