# How the run worked: P70_11_70_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_11_70_111

Page: cote 70, scan 111. Written by tools/done.py from out/progress.log, 2026-12-01 18:39:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 6.

## The log

```
2026-12-01 18:31:12 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=35
2026-12-01 18:32:48 UTC  CROP  P01 P01_c01.jpg scan_box=417,239,567,317 size=700x364
2026-12-01 18:32:48 UTC  CROP  P02 P02_c01.jpg scan_box=641,226,926,311 size=700x209
2026-12-01 18:32:49 UTC  CROP  P02 P02_c02.jpg scan_box=942,233,1127,312 size=700x299
2026-12-01 18:32:49 UTC  CROP  P02 P02_c03.jpg scan_box=1137,228,1410,315 size=700x223
2026-12-01 18:32:50 UTC  CROP  P04 P04_c01.jpg scan_box=989,293,1611,403 size=700x124
2026-12-01 18:32:50 UTC  CROP  P05 P05_c01.jpg scan_box=606,367,763,485 size=700x526
2026-12-01 18:32:50 UTC  CROP  P06 P06_c01.jpg scan_box=575,551,728,754 size=528x700
2026-12-01 18:32:51 UTC  CROP  P06 P06_c02.jpg scan_box=887,623,1117,706 size=700x253
2026-12-01 18:32:51 UTC  CROP  P07 P07_c01.jpg scan_box=1215,778,1600,857 size=700x144
2026-12-01 18:32:52 UTC  CROP  P08 P08_c01.jpg scan_box=869,806,1430,918 size=700x140
2026-12-01 18:32:52 UTC  CROP  P09 P09_c01.jpg scan_box=1425,854,1509,923 size=700x575
2026-12-01 18:32:52 UTC  CROP  P10 P10_c01.jpg scan_box=1341,918,1653,1016 size=700x220
2026-12-01 18:32:53 UTC  CROP  P12 P12_c01.jpg scan_box=1230,1032,1431,1097 size=700x226
2026-12-01 18:32:53 UTC  CROP  P14 P14_c01.jpg scan_box=243,1166,993,1337 size=700x160
2026-12-01 18:32:54 UTC  CROP  P15 P15_c01.jpg scan_box=827,1390,1605,1493 size=700x93
2026-12-01 18:32:55 UTC  CROP  P16 P16_c01.jpg scan_box=562,1533,770,1623 size=700x303
2026-12-01 18:32:55 UTC  CROP  P18 P18_c01.jpg scan_box=131,1609,691,1698 size=700x111
2026-12-01 18:32:55 UTC  CROP  P21 P21_c01.jpg scan_box=1390,1724,1599,1795 size=700x238
2026-12-01 18:32:56 UTC  CROP  P22 P22_c01.jpg scan_box=339,1892,653,1987 size=700x212
2026-12-01 18:32:56 UTC  CROP  P26 P26_c01.jpg scan_box=818,2086,968,2177 size=700x425
2026-12-01 18:32:56 UTC  CROP  P27 P27_c01.jpg scan_box=1410,2096,1578,2166 size=700x292
2026-12-01 18:32:57 UTC  CROP  P29 P29_c01.jpg scan_box=333,2176,434,2246 size=700x485
2026-12-01 18:32:57 UTC  CROP  P30 P30_c01.jpg scan_box=1164,2156,1380,2225 size=700x224
2026-12-01 18:32:57 UTC  CROP  P31 P31_c01.jpg scan_box=559,2242,647,2309 size=700x533
2026-12-01 18:32:58 UTC  CROP  P32 P32_c01.jpg scan_box=934,2245,1055,2314 size=700x399
2026-12-01 18:32:58 UTC  CROP  P33 P33_c01.jpg scan_box=1157,2240,1254,2310 size=700x505
2026-12-01 18:32:59 UTC  CROP  P34 P34_c01.jpg scan_box=1208,2244,1310,2309 size=700x446
2026-12-01 18:32:59 UTC  CROP  P35 P35_c01.jpg scan_box=1484,2240,1630,2321 size=700x388
2026-12-01 18:35:04 UTC  READINGS  places=27 letters=52 seen_sha256=5cbe66502d172aec2951f8ed668f6c931e28ed8e42bb33f6f066e4c8654888bd
2026-12-01 18:36:38 UTC  CROP  P02 P02_c04.jpg scan_box=1238,238,1439,321 size=700x289
2026-12-01 18:36:39 UTC  CROP  P22 P22_c02.jpg scan_box=1025,1805,1181,1882 size=700x346 on=G06
2026-12-01 18:39:50 UTC  APPLY  places=27 changed=16 page_sha256=fe760d21b6be5b4be352770fccd3c68988132fd0ec72165c4cd125dc6a628ce9 answers_sha256=5c4c7aea43d9e523b34a3a3a20dde3009dacb4fc68a5a6c46c1cec9f783fe381 unknown_commands=0
2026-12-01 18:39:50 UTC  DONE  all conditions hold
```
