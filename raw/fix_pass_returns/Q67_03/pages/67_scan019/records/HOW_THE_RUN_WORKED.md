# How the run worked: Q67_03_67_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_03_67_019

Page: cote 67, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 13:17:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:54 UTC  PLACES  places=17 pictures=9 his=0 placed_by_map=41
2026-12-02 12:52:58 UTC  CROP  P01 P01_c01.jpg scan_box=224,109,346,163 size=700x310
2026-12-02 12:53:00 UTC  CROP  P03 P03_c01.jpg scan_box=1440,85,1540,162 size=700x539
2026-12-02 12:53:01 UTC  CROP  P06 P06_c01.jpg scan_box=339,271,441,325 size=700x371
2026-12-02 12:53:01 UTC  CROP  P12 P12_c01.jpg scan_box=1096,503,1170,559 size=700x530
2026-12-02 12:53:02 UTC  CROP  P13 P13_c01.jpg scan_box=1297,519,1349,573 size=674x700
2026-12-02 12:53:03 UTC  CROP  P14 P14_c01.jpg scan_box=544,557,607,615 size=700x644
2026-12-02 12:53:04 UTC  CROP  P15 P15_c01.jpg scan_box=730,571,776,624 size=608x700
2026-12-02 12:53:04 UTC  CROP  P16 P16_c01.jpg scan_box=1015,562,1300,625 size=700x155
2026-12-02 12:53:05 UTC  CROP  P21 P21_c01.jpg scan_box=254,852,369,917 size=700x396
2026-12-02 12:53:06 UTC  CROP  P23 P23_c01.jpg scan_box=1347,960,1484,1041 size=700x414
2026-12-02 12:53:06 UTC  CROP  P24 P24_c01.jpg scan_box=953,1033,1067,1107 size=700x454
2026-12-02 12:53:07 UTC  CROP  P28 P28_c01.jpg scan_box=1425,1235,1585,1308 size=700x319
2026-12-02 12:53:08 UTC  CROP  P29 P29_c01.jpg scan_box=1603,1274,1670,1315 size=700x428
2026-12-02 12:53:08 UTC  CROP  P33 P33_c01.jpg scan_box=344,1810,523,1860 size=700x196
2026-12-02 12:53:09 UTC  CROP  P36 P36_c01.jpg scan_box=790,2054,972,2121 size=700x258
2026-12-02 12:53:10 UTC  CROP  P37 P37_c01.jpg scan_box=1245,2112,1424,2173 size=700x239
2026-12-02 12:53:10 UTC  CROP  P39 P39_c01.jpg scan_box=287,2177,380,2234 size=700x429
2026-12-02 12:53:11 UTC  CROP  P39 P39_c02.jpg scan_box=1222,1972,1308,2020 size=700x391
2026-12-02 12:55:22 UTC  READINGS  places=17 letters=34 seen_sha256=02a1ba80a5bd4fbf33f441a08ca802921667489391ae809927e2c93ff64ce408
2026-12-02 12:56:40 UTC  CROP  X01 X01_c01.jpg scan_box=1101,1812,1190,1858 size=700x362 on=G08
2026-12-02 12:59:26 UTC  APPLY  places=17 changed=8 page_sha256=0a39df3e14d0162a99272cb6d4402a5991b9546a834542a99f32d2d466100cb2 answers_sha256=7c3e18c4ab7447d6d650fe4e55f3e2a31dfccf9a3393627e2f8d693e97204ad0 unknown_commands=0
2026-12-02 12:59:26 UTC  DONE  all conditions hold
2026-12-02 13:17:40 UTC  DONE  all conditions hold
```
