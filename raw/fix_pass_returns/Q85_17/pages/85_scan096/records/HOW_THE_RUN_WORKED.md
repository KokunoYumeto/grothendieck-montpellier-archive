# How the run worked: Q85_17_85_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_17_85_096

Page: cote 85, scan 96. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 15 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 30 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:47:44 UTC  PLACES  places=30 pictures=7 his=0 placed_by_map=29
2026-12-02 12:49:19 UTC  CROP  P01 P01_c01.jpg scan_box=359,29,648,108 size=700x191
2026-12-02 12:49:19 UTC  CROP  P02 P02_c01.jpg scan_box=647,34,762,103 size=700x420
2026-12-02 12:49:20 UTC  CROP  P03 P03_c01.jpg scan_box=776,33,837,96 size=678x700
2026-12-02 12:49:20 UTC  CROP  P04 P04_c01.jpg scan_box=852,31,931,107 size=700x673
2026-12-02 12:49:20 UTC  CROP  P05 P05_c01.jpg scan_box=933,33,1014,113 size=700x691
2026-12-02 12:49:20 UTC  CROP  P07 P07_c01.jpg scan_box=1087,15,1179,116 size=638x700
2026-12-02 12:49:20 UTC  CROP  P10 P10_c01.jpg scan_box=537,107,611,161 size=700x511
2026-12-02 12:49:21 UTC  CROP  P11 P11_c01.jpg scan_box=609,106,716,172 size=700x432
2026-12-02 12:49:21 UTC  CROP  P12 P12_c01.jpg scan_box=738,105,800,167 size=700x700
2026-12-02 12:49:21 UTC  CROP  P13 P13_c01.jpg scan_box=891,134,1056,176 size=700x178
2026-12-02 12:49:21 UTC  CROP  P14 P14_c01.jpg scan_box=379,150,628,212 size=700x174 on=G01
2026-12-02 12:49:21 UTC  CROP  P18 P18_c01.jpg scan_box=1432,240,1643,312 size=700x239 on=G01
2026-12-02 12:49:22 UTC  CROP  P19 P19_c01.jpg scan_box=822,302,1296,398 size=700x142 on=G01
2026-12-02 12:49:22 UTC  CROP  P20 P20_c01.jpg scan_box=369,244,598,297 size=700x162 on=G01
2026-12-02 12:49:22 UTC  CROP  P21 P21_c01.jpg scan_box=1257,323,1478,401 size=700x247 on=G01
2026-12-02 12:49:22 UTC  CROP  P22 P22_c01.jpg scan_box=63,515,608,760 size=700x315 on=G02
2026-12-02 12:49:22 UTC  CROP  P23 P23_c01.jpg scan_box=480,835,922,1019 size=700x291 on=G03
2026-12-02 12:49:23 UTC  CROP  P24 P24_c01.jpg scan_box=1141,784,1436,1042 size=700x612 on=G02
2026-12-02 12:49:23 UTC  CROP  P25 P25_c01.jpg scan_box=1267,1084,1395,1166 size=700x448
2026-12-02 12:49:23 UTC  CROP  P26 P26_c01.jpg scan_box=1085,1318,1205,1398 size=700x467
2026-12-02 12:49:23 UTC  CROP  P27 P27_c01.jpg scan_box=1275,1318,1407,1408 size=700x477
2026-12-02 12:49:24 UTC  CROP  P28 P28_c01.jpg scan_box=1398,1413,1507,1507 size=700x604
2026-12-02 12:49:24 UTC  CROP  P29 P29_c01.jpg scan_box=31,1455,374,1757 size=700x616 on=G05
2026-12-02 12:49:24 UTC  CROP  P30 P30_c01.jpg scan_box=557,1408,896,1619 size=700x436 on=G05
2026-12-02 12:49:25 UTC  CROP  P31 P31_c01.jpg scan_box=697,1808,914,1943 size=700x435
2026-12-02 12:49:25 UTC  CROP  P32 P32_c01.jpg scan_box=1248,1951,1657,2184 size=700x399
2026-12-02 12:49:26 UTC  CROP  P33 P33_c01.jpg scan_box=1193,2183,1652,2350 size=700x255
2026-12-02 12:49:26 UTC  CROP  P34 P34_c01.jpg scan_box=1136,423,1660,739 size=700x422 on=page.jpg
2026-12-02 12:50:55 UTC  CROP  P15 P15_c01.jpg scan_box=889,195,1418,247 size=700x69 on=G01
2026-12-02 12:50:55 UTC  CROP  P17 P17_c01.jpg scan_box=1036,243,1436,296 size=700x93 on=G01
2026-12-02 12:50:55 UTC  CROP  P22 P22_c02.jpg scan_box=378,639,600,774 size=700x426 on=G02
2026-12-02 12:52:16 UTC  READINGS  places=30 letters=60 seen_sha256=6b8330fc3aba0316b96b2686f39f9f8ae09f4a21e19b32c8e725d500a6dac9af
2026-12-02 12:53:01 UTC  CROP  P34 P34_c02.jpg scan_box=1384,599,1556,687 size=700x358 on=page.jpg
2026-12-02 12:53:02 UTC  CROP  P23 P23_c02.jpg scan_box=122,854,336,1047 size=700x631 on=G03
2026-12-02 12:53:02 UTC  CROP  P31 P31_c02.jpg scan_box=329,1961,485,2053 size=700x413 on=G07
2026-12-02 12:54:23 UTC  CROP  P34 P34_c03.jpg scan_box=1540,611,1620,675 size=700x560 on=page.jpg
2026-12-02 12:54:23 UTC  CROP  X01 X01_c01.jpg scan_box=1037,39,1090,112 size=508x700 on=G01
2026-12-02 12:54:23 UTC  CROP  X02 X02_c01.jpg scan_box=386,102,439,152 size=700x660 on=G01
2026-12-02 12:54:23 UTC  CROP  X03 X03_c01.jpg scan_box=470,102,524,156 size=700x700 on=G01
2026-12-02 12:54:24 UTC  CROP  X04 X04_c01.jpg scan_box=377,205,495,259 size=700x320 on=G01
2026-12-02 12:58:25 UTC  APPLY  places=30 changed=30 page_sha256=1fd3e080aa8a8da75bb1dfe8c1d55b72a7e41422d26e066f31e8916b124294d6 answers_sha256=2cbcbe0c215182b55146961e5fa81d31741f0a0b97f02d88ef4bec95b21e6746 unknown_commands=0
2026-12-02 12:58:26 UTC  DONE  all conditions hold
2026-12-02 13:07:19 UTC  APPLY  places=30 changed=30 page_sha256=758d2e1943793477ce87b02bb030c461c354a63da9692a46314f7c2f821a2680 answers_sha256=3dff08b1536a03951dd2f96ea24ffd7892be99f6ac1469a7de2d4719587b8475 unknown_commands=0
2026-12-02 13:07:19 UTC  DONE  all conditions hold
2026-12-02 13:09:38 UTC  APPLY  places=30 changed=30 page_sha256=758d2e1943793477ce87b02bb030c461c354a63da9692a46314f7c2f821a2680 answers_sha256=3dff08b1536a03951dd2f96ea24ffd7892be99f6ac1469a7de2d4719587b8475 unknown_commands=0
2026-12-02 13:09:38 UTC  DONE  all conditions hold
2026-12-02 13:11:23 UTC  APPLY  places=30 changed=30 page_sha256=758d2e1943793477ce87b02bb030c461c354a63da9692a46314f7c2f821a2680 answers_sha256=a3c8237260974c007dd47924a3ba07da65b073859792a30696c1404731f0adca unknown_commands=0
2026-12-02 13:11:23 UTC  DONE  all conditions hold
2026-12-02 13:14:54 UTC  DONE  all conditions hold
```
