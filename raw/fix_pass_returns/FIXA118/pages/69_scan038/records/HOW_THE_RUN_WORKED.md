# How the run worked: FIXA118_69_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA118_69_038

Page: cote 69, scan 38. Written by tools/done.py from out/progress.log, 2026-12-01 11:50:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:17:18 UTC  PLACES  places=21 pictures=9 his=0 placed_by_map=0
2026-12-01 11:18:05 UTC  CROP  P02 P02_c01.jpg scan_box=656,181,802,238 size=700x273
2026-12-01 11:18:05 UTC  CROP  P04 P04_c01.jpg scan_box=345,580,468,643 size=700x359
2026-12-01 11:18:05 UTC  CROP  P05 P05_c01.jpg scan_box=1262,573,1408,635 size=700x297
2026-12-01 11:18:05 UTC  CROP  P06 P06_c01.jpg scan_box=1003,630,1174,698 size=700x278
2026-12-01 11:18:05 UTC  CROP  P07 P07_c01.jpg scan_box=476,690,553,746 size=700x509
2026-12-01 11:18:06 UTC  CROP  P08 P08_c01.jpg scan_box=680,860,1004,939 size=700x171 on=G04
2026-12-01 11:18:06 UTC  CROP  P08 P08_c02.jpg scan_box=742,922,986,1046 size=700x356 on=G04
2026-12-01 11:18:24 UTC  CROP  P09 P09_c01.jpg scan_box=281,1156,477,1224 size=700x243 on=G05
2026-12-01 11:18:24 UTC  CROP  P10 P10_c01.jpg scan_box=289,1231,572,1320 size=700x220 on=G05
2026-12-01 11:18:24 UTC  CROP  P11 P11_c01.jpg scan_box=248,1332,457,1429 size=700x325 on=page.jpg
2026-12-01 11:18:24 UTC  CROP  P12 P12_c01.jpg scan_box=1068,1306,1147,1367 size=700x541 on=G06
2026-12-01 11:18:24 UTC  CROP  P13 P13_c01.jpg scan_box=677,1422,834,1500 size=700x348 on=G07
2026-12-01 11:18:24 UTC  CROP  P14 P14_c01.jpg scan_box=239,1516,467,1585 size=700x212 on=G07
2026-12-01 11:18:24 UTC  CROP  P15 P15_c01.jpg scan_box=966,1585,1206,1693 size=700x315 on=G07
2026-12-01 11:18:38 UTC  CROP  P16 P16_c01.jpg scan_box=1190,1603,1278,1667 size=700x509 on=G08
2026-12-01 11:18:38 UTC  CROP  P17 P17_c01.jpg scan_box=279,1685,358,1745 size=700x532 on=G08
2026-12-01 11:18:38 UTC  CROP  P18 P18_c01.jpg scan_box=256,1815,665,1920 size=700x180 on=page.jpg
2026-12-01 11:18:38 UTC  CROP  P19 P19_c01.jpg scan_box=757,1819,971,1897 size=700x255 on=G09
2026-12-01 11:18:38 UTC  CROP  P20 P20_c01.jpg scan_box=1044,1832,1270,1898 size=700x204 on=G09
2026-12-01 11:18:38 UTC  CROP  P21 P21_c01.jpg scan_box=1188,1908,1264,1967 size=700x543 on=G09
2026-12-01 11:18:54 UTC  CROP  P21 P21_c02.jpg scan_box=1224,1904,1304,1976 size=700x630 on=G09
2026-12-01 11:18:54 UTC  CROP  P08 P08_c03.jpg scan_box=787,852,849,927 size=579x700 on=G04
2026-12-01 11:18:54 UTC  CROP  P01 P01_c01.jpg scan_box=185,22,1356,115 size=700x56 on=page.jpg
2026-12-01 11:19:19 UTC  READINGS  places=21 letters=33 seen_sha256=5fe278b5cce8e3295bf461df313ef2077fbeeaf281d41b32f6992c87e64ef876
2026-12-01 11:19:35 UTC  CROP  P05 P05_c02.jpg scan_box=300,652,581,701 size=700x122 on=G03
2026-12-01 11:19:35 UTC  CROP  P07 P07_c02.jpg scan_box=397,721,493,789 size=700x496 on=G03
2026-12-01 11:19:35 UTC  CROP  P15 P15_c02.jpg scan_box=962,1525,1263,1663 size=700x321 on=page.jpg
2026-12-01 11:19:35 UTC  CROP  P19 P19_c02.jpg scan_box=759,1826,838,1893 size=700x594 on=G09
2026-12-01 11:20:16 UTC  APPLY  places=21 changed=9 page_sha256=36082ae92b4d6dfb592a11da9c7c28e0511a8bb006508a98f4fe6c6a3b80a923 answers_sha256=fc7eb23be499e0009480533f66a0cbfef0e4b1850a0a4b762c7bd76e4d85cc39 unknown_commands=0
2026-12-01 11:20:58 UTC  DONE  all conditions hold
2026-12-01 11:48:33 UTC  CROP  P13 P13_c02.jpg scan_box=286,1440,381,1521 size=700x597 on=G07
2026-12-01 11:48:33 UTC  CROP  P14 P14_c02.jpg scan_box=854,1514,1057,1583 size=700x238 on=G07
2026-12-01 11:48:33 UTC  CROP  P15 P15_c03.jpg scan_box=966,1559,1198,1689 size=700x392 on=G07
2026-12-01 11:49:07 UTC  DONE  all conditions hold
2026-12-01 11:50:19 UTC  APPLY  places=21 changed=9 page_sha256=36082ae92b4d6dfb592a11da9c7c28e0511a8bb006508a98f4fe6c6a3b80a923 answers_sha256=24e9eeab494cccdf2669e868b6358eb41047b612387c7550c0db5eec126c94e0 unknown_commands=0
2026-12-01 11:50:20 UTC  DONE  all conditions hold
2026-12-01 11:50:23 UTC  DONE  all conditions hold
```
