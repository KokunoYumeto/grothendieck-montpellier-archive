# How the run worked: Q97_01_97_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q97_01_97_007

Page: cote 97, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:23:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:39:01 UTC  PLACES  places=22 pictures=4 his=4 placed_by_map=33
2026-12-02 08:40:28 UTC  CROP  P01 P01_c01.jpg scan_box=791,99,1607,212 size=700x97
2026-12-02 08:40:28 UTC  CROP  P04 P04_c01.jpg scan_box=769,710,894,832 size=700x683
2026-12-02 08:40:28 UTC  CROP  P06 P06_c01.jpg scan_box=1162,802,1338,869 size=700x266
2026-12-02 08:40:28 UTC  CROP  P09 P09_c01.jpg scan_box=1178,1135,1432,1221 size=700x237
2026-12-02 08:40:28 UTC  CROP  P10 P10_c01.jpg scan_box=221,1298,310,1381 size=700x653
2026-12-02 08:40:28 UTC  CROP  P13 P13_c01.jpg scan_box=404,1381,608,1454 size=700x250
2026-12-02 08:40:28 UTC  CROP  P14 P14_c01.jpg scan_box=1102,1355,1193,1423 size=700x523
2026-12-02 08:40:29 UTC  CROP  P16 P16_c01.jpg scan_box=1000,1432,1366,1509 size=700x147
2026-12-02 08:40:29 UTC  CROP  P17 P17_c01.jpg scan_box=649,1523,901,1602 size=700x219
2026-12-02 08:40:29 UTC  CROP  P19 P19_c01.jpg scan_box=1446,1506,1633,1584 size=700x292
2026-12-02 08:40:29 UTC  CROP  P20 P20_c01.jpg scan_box=556,1606,1110,1703 size=700x123
2026-12-02 08:40:29 UTC  CROP  P21 P21_c01.jpg scan_box=1001,1606,1093,1676 size=700x533
2026-12-02 08:40:29 UTC  CROP  P23 P23_c01.jpg scan_box=800,1690,1032,1834 size=700x434
2026-12-02 08:40:29 UTC  CROP  P24 P24_c01.jpg scan_box=1452,1700,1665,1842 size=700x467
2026-12-02 08:40:30 UTC  CROP  P25 P25_c01.jpg scan_box=23,1926,171,1999 size=700x345 on=G04
2026-12-02 08:40:30 UTC  CROP  P26 P26_c01.jpg scan_box=750,1887,897,1944 size=700x271 on=G04
2026-12-02 08:40:30 UTC  CROP  P27 P27_c01.jpg scan_box=274,1966,619,2042 size=700x154 on=G04
2026-12-02 08:40:30 UTC  CROP  P29 P29_c01.jpg scan_box=797,1970,981,2026 size=700x213 on=G04
2026-12-02 08:40:30 UTC  CROP  P31 P31_c01.jpg scan_box=1304,1968,1531,2019 size=700x157 on=G04
2026-12-02 08:40:30 UTC  CROP  P32 P32_c01.jpg scan_box=562,2025,797,2111 size=700x256 on=G04
2026-12-02 08:40:30 UTC  CROP  P32 P32_c02.jpg scan_box=783,1998,1463,2061 size=700x65 on=G04
2026-12-02 08:40:31 UTC  CROP  P33 P33_c01.jpg scan_box=1003,2057,1566,2112 size=700x68 on=G04
2026-12-02 08:41:24 UTC  CROP  P01 P01_c02.jpg scan_box=872,105,1128,195 size=700x246
2026-12-02 08:41:24 UTC  CROP  P26 P26_c02.jpg scan_box=586,1881,714,1942 size=700x334 on=G04
2026-12-02 08:41:25 UTC  CROP  P20 P20_c02.jpg scan_box=556,1606,800,1703 size=700x278
2026-12-02 08:42:46 UTC  READINGS  places=22 letters=44 seen_sha256=329ecea42be16ad16314b5c01186d59bd715eb530af34f28c87f05bd47de0248
2026-12-02 08:45:54 UTC  APPLY  places=22 changed=7 page_sha256=c6cd04c1b2f50a29844484fcbe308f4e872aee7f7bb6cf9a4c4af7b52801bdca answers_sha256=a5add0a9208787d42ede80af0c1e707f2a867808eaa278f1fb367e05ce40decb unknown_commands=0
2026-12-02 08:45:55 UTC  DONE  all conditions hold
2026-12-02 09:23:43 UTC  DONE  all conditions hold
```
