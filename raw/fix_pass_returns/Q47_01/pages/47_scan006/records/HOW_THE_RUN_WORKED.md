# How the run worked: Q47_01_47_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q47_01_47_006

Page: cote 47, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 12:16:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 6 |
| medium | 8 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:07:21 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=40
2026-12-03 12:08:37 UTC  CROP  P01 P01_c01.jpg scan_box=363,58,493,176 size=700x635
2026-12-03 12:08:37 UTC  CROP  P03 P03_c01.jpg scan_box=972,128,1287,204 size=700x169
2026-12-03 12:08:38 UTC  CROP  P06 P06_c01.jpg scan_box=230,351,978,443 size=700x86
2026-12-03 12:08:38 UTC  CROP  P06 P06_c02.jpg scan_box=440,435,980,538 size=700x134
2026-12-03 12:08:38 UTC  CROP  P08 P08_c01.jpg scan_box=1325,473,1629,553 size=700x184
2026-12-03 12:08:39 UTC  CROP  P09 P09_c01.jpg scan_box=914,615,1080,702 size=700x367
2026-12-03 12:08:39 UTC  CROP  P10 P10_c01.jpg scan_box=1196,607,1480,706 size=700x244
2026-12-03 12:08:40 UTC  CROP  P11 P11_c01.jpg scan_box=1105,704,1654,801 size=700x124
2026-12-03 12:08:40 UTC  CROP  P12 P12_c01.jpg scan_box=854,787,1133,877 size=700x226
2026-12-03 12:08:40 UTC  CROP  P15 P15_c01.jpg scan_box=474,864,841,939 size=700x143
2026-12-03 12:08:41 UTC  CROP  P16 P16_c01.jpg scan_box=366,913,870,987 size=700x103
2026-12-03 12:08:41 UTC  CROP  P18 P18_c01.jpg scan_box=1316,857,1650,934 size=700x161
2026-12-03 12:08:42 UTC  CROP  P20 P20_c01.jpg scan_box=1383,1021,1645,1109 size=700x235
2026-12-03 12:08:42 UTC  CROP  P21 P21_c01.jpg scan_box=778,1180,1198,1273 size=700x155
2026-12-03 12:08:42 UTC  CROP  P22 P22_c01.jpg scan_box=735,1299,826,1373 size=700x569
2026-12-03 12:10:01 UTC  CROP  P23 P23_c01.jpg scan_box=1426,1218,1589,1296 size=700x335
2026-12-03 12:10:01 UTC  CROP  P24 P24_c01.jpg scan_box=693,1353,855,1438 size=700x367
2026-12-03 12:10:01 UTC  CROP  P25 P25_c01.jpg scan_box=920,1343,1061,1423 size=700x397
2026-12-03 12:10:02 UTC  CROP  P26 P26_c01.jpg scan_box=331,1478,496,1546 size=700x288
2026-12-03 12:10:02 UTC  CROP  P27 P27_c01.jpg scan_box=775,1432,1019,1505 size=700x209
2026-12-03 12:10:03 UTC  CROP  P28 P28_c01.jpg scan_box=1478,1395,1648,1469 size=700x305
2026-12-03 12:10:03 UTC  CROP  P29 P29_c01.jpg scan_box=253,1541,336,1609 size=700x573
2026-12-03 12:10:04 UTC  CROP  P30 P30_c01.jpg scan_box=233,1561,555,1631 size=700x152
2026-12-03 12:10:04 UTC  CROP  P32 P32_c01.jpg scan_box=1318,1715,1512,1779 size=700x231
2026-12-03 12:10:04 UTC  CROP  P34 P34_c01.jpg scan_box=635,1830,786,1889 size=700x274
2026-12-03 12:10:05 UTC  CROP  P35 P35_c01.jpg scan_box=1301,1796,1600,1861 size=700x152
2026-12-03 12:10:05 UTC  CROP  P40 P40_c01.jpg scan_box=1289,1945,1594,2023 size=700x179
2026-12-03 12:10:06 UTC  CROP  P41 P41_c01.jpg scan_box=7,788,306,949 size=700x377 on=G03
2026-12-03 12:11:17 UTC  CROP  P01 P01_c02.jpg scan_box=271,42,383,117 size=700x469
2026-12-03 12:11:18 UTC  CROP  P33 P33_c01.jpg scan_box=237,1828,541,1906 size=700x180 on=G05
2026-12-03 12:11:18 UTC  CROP  P41 P41_c02.jpg scan_box=180,875,266,951 size=700x619 on=G03
2026-12-03 12:12:00 UTC  READINGS  places=28 letters=55 seen_sha256=16403bf708869672778939944bee136ef0c2781e24273bc17fd22c3e046b282e
2026-12-03 12:14:38 UTC  APPLY  places=28 changed=8 page_sha256=5bd183e3e965725f0d70759ff10b6ca5ec9e0fd14b217bb82750c9e771f60762 answers_sha256=a1539899e7bf3c7f5739e364af9ddd567a62ec3ca7c714c1cb2d5a92079899c1 unknown_commands=1
2026-12-03 12:14:38 UTC  DONE  all conditions hold
2026-12-03 12:16:03 UTC  APPLY  places=28 changed=8 page_sha256=95e0a174b0b7525d7204790589f8c48a17c7c52740c6fe51a3b7e43c9fb5d35f answers_sha256=8442c03fa2feb5da21d0c356abe830acef6c6458f33e17496e45beb4e846ed61 unknown_commands=0
2026-12-03 12:16:03 UTC  DONE  all conditions hold
```
