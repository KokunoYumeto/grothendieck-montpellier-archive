# How the run worked: Q23_01_23_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_01_23_019

Page: cote 23, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:23:32 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=34
2026-12-02 12:25:25 UTC  CROP  P05 P05_c01.jpg scan_box=348,310,501,366 size=700x256
2026-12-02 12:25:25 UTC  CROP  P07 P07_c01.jpg scan_box=1499,325,1618,384 size=700x347
2026-12-02 12:25:25 UTC  CROP  P08 P08_c01.jpg scan_box=717,382,802,438 size=700x461
2026-12-02 12:25:25 UTC  CROP  P10 P10_c01.jpg scan_box=611,561,927,651 size=700x199
2026-12-02 12:25:26 UTC  CROP  P10 P10_c02.jpg scan_box=1212,663,1538,757 size=700x202
2026-12-02 12:25:26 UTC  CROP  P11 P11_c01.jpg scan_box=374,621,474,866 size=286x700
2026-12-02 12:25:26 UTC  CROP  P12 P12_c01.jpg scan_box=758,761,906,865 size=700x492
2026-12-02 12:25:26 UTC  CROP  P13 P13_c01.jpg scan_box=894,757,1067,865 size=700x437
2026-12-02 12:25:27 UTC  CROP  P14 P14_c01.jpg scan_box=1376,781,1580,877 size=700x329
2026-12-02 12:25:27 UTC  CROP  P15 P15_c01.jpg scan_box=643,996,878,1116 size=700x357
2026-12-02 12:25:27 UTC  CROP  P15 P15_c02.jpg scan_box=958,998,1233,1120 size=700x311
2026-12-02 12:25:27 UTC  CROP  P16 P16_c01.jpg scan_box=738,1153,1289,1258 size=700x133
2026-12-02 12:25:28 UTC  CROP  P17 P17_c01.jpg scan_box=1271,1169,1399,1240 size=700x388
2026-12-02 12:25:28 UTC  CROP  P18 P18_c01.jpg scan_box=892,1250,1158,1329 size=700x208
2026-12-02 12:25:28 UTC  CROP  P20 P20_c01.jpg scan_box=731,1313,1061,1404 size=700x193
2026-12-02 12:25:28 UTC  CROP  P21 P21_c01.jpg scan_box=993,1374,1082,1449 size=700x590
2026-12-02 12:25:29 UTC  CROP  P23 P23_c01.jpg scan_box=587,1450,974,1683 size=700x421
2026-12-02 12:25:29 UTC  CROP  P24 P24_c01.jpg scan_box=764,1708,833,1798 size=537x700
2026-12-02 12:25:29 UTC  CROP  P25 P25_c01.jpg scan_box=970,1664,1238,1772 size=700x282
2026-12-02 12:25:30 UTC  CROP  P27 P27_c01.jpg scan_box=1283,1713,1388,1791 size=700x520
2026-12-02 12:25:30 UTC  CROP  P29 P29_c01.jpg scan_box=347,1946,429,2013 size=700x572
2026-12-02 12:25:30 UTC  CROP  P31 P31_c01.jpg scan_box=1339,1906,1563,2007 size=700x316
2026-12-02 12:25:31 UTC  CROP  P35 P35_c01.jpg scan_box=439,722,684,936 size=700x611
2026-12-02 12:25:31 UTC  CROP  P37 P37_c01.jpg scan_box=45,909,497,1452 size=583x700
2026-12-02 12:28:32 UTC  READINGS  places=23 letters=44 seen_sha256=b05b3516304206cb78aad871e665aa2ae1c1728ca513d2824886bb7aff0a79cf
2026-12-02 12:30:42 UTC  CROP  P37 P37_c02.jpg scan_box=172,920,420,1234 size=553x700
2026-12-02 12:30:42 UTC  CROP  P37 P37_c03.jpg scan_box=305,985,497,1272 size=468x700
2026-12-02 12:30:42 UTC  CROP  P33 P33_c01.jpg scan_box=555,2000,798,2087 size=700x251 on=G05
2026-12-02 12:30:42 UTC  CROP  X01 X01_c01.jpg scan_box=660,1709,753,1790 size=700x610 on=G04
2026-12-02 12:34:09 UTC  APPLY  places=23 changed=5 page_sha256=ad0ac1c7606871b49d7b1bd8e1b161fc02ea0a1359f52f9c552e299201db291f answers_sha256=3596fd4dfe060e28e95eda4c4be00c4f54d7e97bf3ba053bdcddc7c004392ac6 unknown_commands=0
2026-12-02 12:34:09 UTC  DONE  all conditions hold
2026-12-02 13:00:21 UTC  DONE  all conditions hold
```
