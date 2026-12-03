# How the run worked: Q161x5_02_161-5_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x5_02_161-5_027

Page: cote 161-5, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 09:02:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:45:09 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=27
2026-12-03 08:46:49 UTC  CROP  P01 P01_c01.jpg scan_box=463,32,743,192 size=700x400
2026-12-03 08:46:49 UTC  CROP  P03 P03_c01.jpg scan_box=222,142,405,253 size=700x425
2026-12-03 08:46:49 UTC  CROP  P04 P04_c01.jpg scan_box=443,180,570,237 size=700x314
2026-12-03 08:46:49 UTC  CROP  P06 P06_c01.jpg scan_box=1108,164,1697,253 size=700x106
2026-12-03 08:46:49 UTC  CROP  P07 P07_c01.jpg scan_box=789,252,1004,363 size=700x361
2026-12-03 08:46:50 UTC  CROP  P07 P07_c02.jpg scan_box=1005,239,1462,398 size=700x244
2026-12-03 08:46:50 UTC  CROP  P08 P08_c01.jpg scan_box=232,344,322,435 size=692x700
2026-12-03 08:46:50 UTC  CROP  P09 P09_c01.jpg scan_box=711,352,844,428 size=700x400
2026-12-03 08:46:50 UTC  CROP  P12 P12_c01.jpg scan_box=647,410,1131,583 size=700x250
2026-12-03 08:46:50 UTC  CROP  P13 P13_c01.jpg scan_box=534,562,649,645 size=700x505
2026-12-03 08:46:50 UTC  CROP  P14 P14_c01.jpg scan_box=1109,535,1695,670 size=700x161
2026-12-03 08:46:51 UTC  CROP  P15 P15_c01.jpg scan_box=476,674,1026,763 size=700x113
2026-12-03 08:46:51 UTC  CROP  P16 P16_c01.jpg scan_box=1124,657,1329,739 size=700x280
2026-12-03 08:46:51 UTC  CROP  P18 P18_c01.jpg scan_box=600,852,1029,951 size=700x162
2026-12-03 08:46:51 UTC  CROP  P20 P20_c01.jpg scan_box=719,975,1006,1104 size=700x315
2026-12-03 08:46:51 UTC  CROP  P21 P21_c01.jpg scan_box=293,1105,408,1199 size=700x572
2026-12-03 08:46:51 UTC  CROP  P22 P22_c01.jpg scan_box=524,1198,978,1357 size=700x245
2026-12-03 08:46:52 UTC  CROP  P22 P22_c02.jpg scan_box=952,1198,1372,1353 size=700x258
2026-12-03 08:46:52 UTC  CROP  P23 P23_c01.jpg scan_box=297,1351,718,1432 size=700x135
2026-12-03 08:46:52 UTC  CROP  P24 P24_c01.jpg scan_box=1382,1329,1658,1425 size=700x243
2026-12-03 08:46:52 UTC  CROP  P26 P26_c01.jpg scan_box=1444,1413,1695,1507 size=700x262
2026-12-03 08:46:52 UTC  CROP  P27 P27_c01.jpg scan_box=476,1515,739,1607 size=700x245
2026-12-03 08:49:00 UTC  CROP  P12 P12_c02.jpg scan_box=782,489,878,565 size=700x554
2026-12-03 08:49:00 UTC  CROP  P15 P15_c02.jpg scan_box=401,664,707,769 size=700x240
2026-12-03 08:49:56 UTC  READINGS  places=20 letters=37 seen_sha256=6971bb0d5efa91358ad22e13a2f2bd42261dab6772559cb74aaa6ecb42124cf0
2026-12-03 08:54:58 UTC  APPLY  places=20 changed=12 page_sha256=6769b2899ec351239e23ee1550d0837a71cc2c901259d4a20d85f1fc091860cf answers_sha256=e14ec29a48a6c30571a7218f78e5426e9b96fdd38b15ab1fd71002858c20cbe8 unknown_commands=0
2026-12-03 08:54:58 UTC  DONE  all conditions hold
2026-12-03 09:02:08 UTC  DONE  all conditions hold
```
