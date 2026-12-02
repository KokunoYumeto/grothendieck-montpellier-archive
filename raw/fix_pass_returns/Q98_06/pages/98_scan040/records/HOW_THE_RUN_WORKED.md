# How the run worked: Q98_06_98_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_06_98_040

Page: cote 98, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 12 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 20 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:05 UTC  PLACES  places=29 pictures=7 his=0 placed_by_map=42
2026-12-02 11:44:28 UTC  CROP  P01 P01_c01.jpg scan_box=337,111,503,192 size=700x342
2026-12-02 11:44:28 UTC  CROP  P02 P02_c01.jpg scan_box=559,103,1042,226 size=700x178 on=page.jpg
2026-12-02 11:44:28 UTC  CROP  P03 P03_c01.jpg scan_box=310,246,354,306 size=513x700
2026-12-02 11:44:28 UTC  CROP  P05 P05_c01.jpg scan_box=534,202,635,277 size=700x520
2026-12-02 11:44:28 UTC  CROP  P10 P10_c01.jpg scan_box=455,322,619,387 size=700x277
2026-12-02 11:44:28 UTC  CROP  P12 P12_c01.jpg scan_box=752,329,986,390 size=700x182
2026-12-02 11:44:29 UTC  CROP  P17 P17_c01.jpg scan_box=847,550,1123,680 size=700x330
2026-12-02 11:44:29 UTC  CROP  P18 P18_c01.jpg scan_box=502,719,881,799 size=700x148
2026-12-02 11:44:29 UTC  CROP  P21 P21_c01.jpg scan_box=385,938,592,1000 size=700x210
2026-12-02 11:44:29 UTC  CROP  P22 P22_c01.jpg scan_box=747,914,1078,1000 size=700x182
2026-12-02 11:44:29 UTC  CROP  P24 P24_c01.jpg scan_box=895,1032,1112,1092 size=700x194
2026-12-02 11:44:29 UTC  CROP  P26 P26_c01.jpg scan_box=1265,1021,1398,1092 size=700x374
2026-12-02 11:44:30 UTC  CROP  P28 P28_c01.jpg scan_box=384,1126,517,1197 size=700x374
2026-12-02 11:44:30 UTC  CROP  P29 P29_c01.jpg scan_box=714,1111,1078,1193 size=700x158
2026-12-02 11:44:30 UTC  CROP  P30 P30_c01.jpg scan_box=493,1172,841,1308 size=700x274
2026-12-02 11:44:30 UTC  CROP  P30 P30_c02.jpg scan_box=867,1194,1222,1321 size=700x250
2026-12-02 11:44:30 UTC  CROP  P30 P30_c03.jpg scan_box=1285,1192,1578,1321 size=700x308
2026-12-02 11:44:31 UTC  CROP  P31 P31_c01.jpg scan_box=989,1323,1472,1421 size=700x142
2026-12-02 11:44:31 UTC  CROP  P33 P33_c01.jpg scan_box=776,1423,1073,1509 size=700x203
2026-12-02 11:44:31 UTC  CROP  P34 P34_c01.jpg scan_box=1103,1429,1213,1515 size=700x547
2026-12-02 11:44:31 UTC  CROP  P36 P36_c01.jpg scan_box=896,1511,1248,1603 size=700x183
2026-12-02 11:44:31 UTC  CROP  P37 P37_c01.jpg scan_box=674,1598,985,1715 size=700x263
2026-12-02 11:44:31 UTC  CROP  P37 P37_c02.jpg scan_box=990,1582,1595,1711 size=700x149
2026-12-02 11:44:32 UTC  CROP  P38 P38_c01.jpg scan_box=679,1767,1094,1875 size=700x182
2026-12-02 11:44:32 UTC  CROP  P38 P38_c02.jpg scan_box=1101,1762,1668,1881 size=700x147
2026-12-02 11:44:32 UTC  CROP  P39 P39_c01.jpg scan_box=811,1994,1185,2082 size=700x165
2026-12-02 11:44:32 UTC  CROP  P41 P41_c01.jpg scan_box=506,2071,719,2133 size=700x204
2026-12-02 11:44:32 UTC  CROP  P42 P42_c01.jpg scan_box=718,2062,939,2136 size=700x234
2026-12-02 11:44:33 UTC  CROP  P43 P43_c01.jpg scan_box=82,1220,469,1573 size=700x639 on=G04
2026-12-02 11:44:33 UTC  CROP  P44 P44_c01.jpg scan_box=34,1698,452,2108 size=700x687 on=page.jpg
2026-12-02 11:45:45 UTC  CROP  P30 P30_c04.jpg scan_box=1276,1269,1388,1320 size=700x319
2026-12-02 11:45:45 UTC  CROP  P39 P39_c02.jpg scan_box=808,1950,940,2063 size=700x599
2026-12-02 11:45:45 UTC  CROP  P44 P44_c02.jpg scan_box=61,1943,460,2142 size=700x349 on=page.jpg
2026-12-02 11:47:21 UTC  READINGS  places=29 letters=55 seen_sha256=9273e5d7c010ec6df73378a2ae929de1b4189caa7a97544ab529df15fabc97fd
2026-12-02 11:52:16 UTC  APPLY  places=29 changed=7 page_sha256=8b5cfabf3a2aad570c27730aeb7c9dc80c67834dd27c1940973759db6cbd916e answers_sha256=be82b81e40a535d4c41243ab22954feba9cece7ea9ecde6a2d3e0d24b79a4d5a unknown_commands=1
2026-12-02 11:52:16 UTC  DONE  all conditions hold
2026-12-02 12:07:33 UTC  APPLY  places=29 changed=7 page_sha256=8b5cfabf3a2aad570c27730aeb7c9dc80c67834dd27c1940973759db6cbd916e answers_sha256=db9566affa8140d279a7c2530fb0e36687c2ececfec9250cfedbe2b1afddeffc unknown_commands=1
2026-12-02 12:07:33 UTC  DONE  all conditions hold
2026-12-02 12:07:50 UTC  DONE  all conditions hold
```
