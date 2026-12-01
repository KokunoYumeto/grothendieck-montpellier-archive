# How the run worked: FIXB01_70_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB01_70_013

Page: cote 70, scan 13. Written by tools/done.py from out/progress.log, 2026-12-01 11:36:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:31:16 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=0
2026-12-01 11:31:46 UTC  CROP  P01 P01_c01.jpg scan_box=375,35,998,168 size=700x149 on=page.jpg
2026-12-01 11:31:47 UTC  CROP  P02 P02_c01.jpg scan_box=550,30,903,196 size=700x329
2026-12-01 11:31:48 UTC  CROP  P03 P03_c01.jpg scan_box=243,336,776,439 size=700x135
2026-12-01 11:31:48 UTC  CROP  P04 P04_c01.jpg scan_box=239,447,763,551 size=700x139
2026-12-01 11:31:48 UTC  CROP  P04 P04_c02.jpg scan_box=776,447,1271,541 size=700x133
2026-12-01 11:31:49 UTC  CROP  P05 P05_c01.jpg scan_box=259,534,1002,707 size=700x163 on=page.jpg
2026-12-01 11:31:50 UTC  CROP  P05 P05_c02.jpg scan_box=885,522,1536,671 size=700x160 on=page.jpg
2026-12-01 11:32:04 UTC  CROP  P02 P02_c02.jpg scan_box=395,170,740,323 size=700x310 on=G02
2026-12-01 11:32:04 UTC  CROP  P05 P05_c03.jpg scan_box=486,650,1117,842 size=700x213 on=page.jpg
2026-12-01 11:32:05 UTC  CROP  P05 P05_c04.jpg scan_box=1105,602,1612,746 size=700x199 on=page.jpg
2026-12-01 11:32:05 UTC  CROP  P05 P05_c05.jpg scan_box=642,822,1564,1042 size=700x167 on=page.jpg
2026-12-01 11:32:06 UTC  CROP  P05 P05_c06.jpg scan_box=339,1037,1018,1174 size=700x141 on=page.jpg
2026-12-01 11:32:07 UTC  CROP  P05 P05_c07.jpg scan_box=965,1005,1560,1197 size=700x226 on=page.jpg
2026-12-01 11:32:07 UTC  CROP  P05 P05_c08.jpg scan_box=610,1197,1341,1413 size=700x207 on=page.jpg
2026-12-01 11:33:08 UTC  CROP  P05 P05_c09.jpg scan_box=638,1369,1381,1684 size=700x297 on=page.jpg
2026-12-01 11:33:09 UTC  CROP  P05 P05_c10.jpg scan_box=658,1181,1002,1309 size=700x260 on=page.jpg
2026-12-01 11:33:09 UTC  CROP  P05 P05_c11.jpg scan_box=1137,930,1552,1010 size=700x135 on=page.jpg
2026-12-01 11:33:10 UTC  CROP  P06 P06_c01.jpg scan_box=395,1688,1576,1880 size=700x114 on=page.jpg
2026-12-01 11:33:10 UTC  CROP  P06 P06_c02.jpg scan_box=598,1872,1628,2036 size=700x111 on=page.jpg
2026-12-01 11:33:11 UTC  CROP  P07 P07_c01.jpg scan_box=298,1819,546,1907 size=700x248
2026-12-01 11:33:12 UTC  CROP  P07 P07_c02.jpg scan_box=48,1908,651,1998 size=700x104
2026-12-01 11:33:12 UTC  CROP  P08 P08_c01.jpg scan_box=131,2043,686,2319 size=700x348 on=page.jpg
2026-12-01 11:33:29 UTC  CROP  P06 P06_c03.jpg scan_box=159,1719,414,1820 size=700x277 on=G04
2026-12-01 11:33:30 UTC  CROP  P08 P08_c02.jpg scan_box=143,2007,599,2175 size=700x258 on=page.jpg
2026-12-01 11:34:26 UTC  READINGS  places=8 letters=14 seen_sha256=bf6613b8c85c7c08fff16d0a15f925cbc7b8f9f6b8cb38496a44b288d6026baf
2026-12-01 11:35:47 UTC  APPLY  places=8 changed=5 page_sha256=1fecf53b20b904b071df3a973b32d7406fdeb66932eb72b75fe8d74c0378e5b4 answers_sha256=a30b69e7257cf0195d253d47cebb59c823430db5e9b29cc9b8179fbd355051f8 unknown_commands=0
2026-12-01 11:36:06 UTC  DONE  all conditions hold
2026-12-01 11:36:39 UTC  DONE  all conditions hold
```
