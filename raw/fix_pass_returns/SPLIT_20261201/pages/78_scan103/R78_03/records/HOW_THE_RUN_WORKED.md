# How the run worked: R78_03_78_103

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R78_03_78_103

Page: cote 78, scan 103. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:53:23 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=17
2026-12-01 17:54:10 UTC  CROP  P02 P02_c01.jpg scan_box=1179,83,1519,171 size=700x181
2026-12-01 17:54:10 UTC  CROP  P06 P06_c01.jpg scan_box=928,404,1050,482 size=700x448
2026-12-01 17:54:10 UTC  CROP  P10 P10_c01.jpg scan_box=262,623,688,704 size=700x133
2026-12-01 17:54:10 UTC  CROP  P12 P12_c01.jpg scan_box=1065,609,1560,721 size=700x158
2026-12-01 17:54:11 UTC  CROP  P13 P13_c01.jpg scan_box=826,732,1006,823 size=700x354
2026-12-01 17:54:11 UTC  CROP  P15 P15_c01.jpg scan_box=506,871,643,932 size=700x312
2026-12-01 17:54:11 UTC  CROP  P17 P17_c01.jpg scan_box=277,927,579,1046 size=700x276
2026-12-01 17:54:14 UTC  CROP  P19 P19_c01.jpg scan_box=721,1071,864,1151 size=700x392
2026-12-01 17:54:14 UTC  CROP  P22 P22_c01.jpg scan_box=1407,1063,1550,1147 size=700x411
2026-12-01 17:54:15 UTC  CROP  P22 P22_c02.jpg scan_box=281,1190,622,1261 size=700x146
2026-12-01 17:54:15 UTC  CROP  P28 P28_c01.jpg scan_box=490,1409,936,1490 size=700x127
2026-12-01 17:54:15 UTC  CROP  P30 P30_c01.jpg scan_box=287,1526,440,1603 size=700x352
2026-12-01 17:54:16 UTC  CROP  P31 P31_c01.jpg scan_box=438,1490,839,1594 size=700x182
2026-12-01 17:54:16 UTC  CROP  P33 P33_c01.jpg scan_box=1205,1504,1355,1565 size=700x285
2026-12-01 17:54:16 UTC  CROP  P38 P38_c01.jpg scan_box=514,1704,648,1786 size=700x428
2026-12-01 17:54:17 UTC  CROP  P44 P44_c01.jpg scan_box=1224,1813,1383,1886 size=700x321
2026-12-01 17:54:17 UTC  CROP  P45 P45_c01.jpg scan_box=461,1958,571,2032 size=700x471
2026-12-01 17:54:17 UTC  CROP  P47 P47_c01.jpg scan_box=813,2200,1205,2322 size=700x218
2026-12-01 17:54:18 UTC  CROP  P47 P47_c02.jpg scan_box=1180,2200,1621,2304 size=700x165
2026-12-01 17:55:24 UTC  READINGS  places=17 letters=33 seen_sha256=f420969c6e452c8ac41253510f80ec8a26d8d6d43bd1aef3c5b855f61e8a20f1
2026-12-01 17:57:18 UTC  APPLY  places=17 changed=7 page_sha256=f605d9a3c63648ec2201a9e0b529285a4ee2e9dbfc0852650a0760bc89f3fc4a answers_sha256=89982258354b2082b93a3aff36593dbf6bc5a88a806112f8de2a6914c1804fe7 unknown_commands=0
2026-12-01 17:57:18 UTC  DONE  all conditions hold
2026-12-01 18:11:06 UTC  DONE  all conditions hold
```
