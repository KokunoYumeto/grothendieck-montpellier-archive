# How the run worked: Q161x6_01_161-6_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_01_161-6_006

Page: cote 161-6, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 21 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 8.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:44 UTC  PLACES  places=28 pictures=8 his=0 placed_by_map=47
2026-12-02 09:18:54 UTC  CROP  P02 P02_c01.jpg scan_box=1051,115,1484,184 size=700x112
2026-12-02 09:18:54 UTC  CROP  P02 P02_c02.jpg scan_box=1438,108,1711,196 size=700x226
2026-12-02 09:18:54 UTC  CROP  P03 P03_c01.jpg scan_box=664,225,870,301 size=700x258
2026-12-02 09:18:54 UTC  CROP  P04 P04_c01.jpg scan_box=1228,218,1412,294 size=700x289
2026-12-02 09:18:55 UTC  CROP  P05 P05_c01.jpg scan_box=1390,247,1534,303 size=700x272
2026-12-02 09:18:55 UTC  CROP  P06 P06_c01.jpg scan_box=950,349,1054,425 size=700x512
2026-12-02 09:18:55 UTC  CROP  P07 P07_c01.jpg scan_box=430,444,548,508 size=700x380
2026-12-02 09:18:55 UTC  CROP  P09 P09_c01.jpg scan_box=1390,420,1472,493 size=700x623
2026-12-02 09:18:55 UTC  CROP  P11 P11_c01.jpg scan_box=660,576,831,642 size=700x270
2026-12-02 09:18:55 UTC  CROP  P12 P12_c01.jpg scan_box=908,569,1211,645 size=700x176
2026-12-02 09:18:55 UTC  CROP  P14 P14_c01.jpg scan_box=284,627,690,681 size=700x93
2026-12-02 09:18:56 UTC  CROP  P16 P16_c01.jpg scan_box=752,720,1081,791 size=700x151
2026-12-02 09:18:56 UTC  CROP  P20 P20_c01.jpg scan_box=659,865,736,930 size=700x591
2026-12-02 09:18:56 UTC  CROP  P21 P21_c01.jpg scan_box=960,862,1093,927 size=700x342
2026-12-02 09:18:56 UTC  CROP  P23 P23_c01.jpg scan_box=315,914,482,991 size=700x323
2026-12-02 09:18:56 UTC  CROP  P26 P26_c01.jpg scan_box=526,1125,653,1185 size=700x331
2026-12-02 09:18:56 UTC  CROP  P29 P29_c01.jpg scan_box=1111,1687,1194,1739 size=700x439
2026-12-02 09:18:57 UTC  CROP  P30 P30_c01.jpg scan_box=1325,1684,1533,1738 size=700x182
2026-12-02 09:18:57 UTC  CROP  P36 P36_c01.jpg scan_box=1134,1721,1639,1769 size=700x67
2026-12-02 09:18:57 UTC  CROP  P39 P39_c01.jpg scan_box=855,1889,908,1939 size=700x660
2026-12-02 09:18:57 UTC  CROP  P40 P40_c01.jpg scan_box=1450,1870,1688,1939 size=700x203
2026-12-02 09:18:57 UTC  CROP  P41 P41_c01.jpg scan_box=446,1953,773,2016 size=700x135
2026-12-02 09:18:57 UTC  CROP  P42 P42_c01.jpg scan_box=305,2004,510,2085 size=700x277
2026-12-02 09:18:58 UTC  CROP  P43 P43_c01.jpg scan_box=621,1999,762,2085 size=700x427
2026-12-02 09:18:58 UTC  CROP  P45 P45_c01.jpg scan_box=1196,2025,1570,2083 size=700x109
2026-12-02 09:18:58 UTC  CROP  P46 P46_c01.jpg scan_box=498,2137,613,2212 size=700x457
2026-12-02 09:18:58 UTC  CROP  P47 P47_c01.jpg scan_box=783,2150,1234,2213 size=700x98
2026-12-02 09:18:58 UTC  CROP  P48 P48_c01.jpg scan_box=964,20,1198,73 size=700x159 on=G01
2026-12-02 09:18:58 UTC  CROP  P48 P48_c02.jpg scan_box=1401,16,1697,68 size=700x123 on=G01
2026-12-02 09:18:58 UTC  CROP  P48 P48_c03.jpg scan_box=542,70,819,182 size=700x283 on=G01
2026-12-02 09:18:59 UTC  CROP  P49 P49_c01.jpg scan_box=19,124,308,369 size=700x593 on=G01
2026-12-02 09:19:33 UTC  CROP  P22 P22_c01.jpg scan_box=1372,857,1479,918 size=700x399
2026-12-02 09:19:33 UTC  CROP  P24 P24_c01.jpg scan_box=1282,936,1371,986 size=700x393
2026-12-02 09:19:33 UTC  CROP  P28 P28_c01.jpg scan_box=281,1616,547,1673 size=700x150
2026-12-02 09:19:33 UTC  CROP  P48 P48_c04.jpg scan_box=888,91,1087,142 size=700x179 on=G01
2026-12-02 09:21:09 UTC  READINGS  places=28 letters=54 seen_sha256=78a27261722cbfb511019bd82b6bdfe6c01dee9be9ae9b41d016256cd9d4ccf5
2026-12-02 09:23:03 UTC  CROP  X02 X02_c01.jpg scan_box=835,999,904,1061 size=700x629 on=G04
2026-12-02 09:24:35 UTC  APPLY  places=28 changed=9 page_sha256=8cc017ac74eace64a3c2adb3930c8e2c4b61e282782353527025cf0d1f52d4d8 answers_sha256=60ec21eeb323d14191760664d01a3f97abe7c28fc4e245ba668a2fcfd4a0ebaa unknown_commands=0
2026-12-02 09:24:35 UTC  DONE  all conditions hold
2026-12-02 09:46:44 UTC  APPLY  places=28 changed=9 page_sha256=8cc017ac74eace64a3c2adb3930c8e2c4b61e282782353527025cf0d1f52d4d8 answers_sha256=490317720e890153c2c965e8c814eb8ad718117737337ebf936da31cbff79750 unknown_commands=0
2026-12-02 09:46:44 UTC  DONE  all conditions hold
2026-12-02 09:48:00 UTC  DONE  all conditions hold
```
