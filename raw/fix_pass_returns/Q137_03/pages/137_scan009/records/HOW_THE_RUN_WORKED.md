# How the run worked: Q137_03_137_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_03_137_009

Page: cote 137, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 12:06:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 12 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| changed, without a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: P13 (none (G02 x1.00)), P34 (none (G05 x1.00)).

## The log

```
2026-12-03 11:58:44 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=38
2026-12-03 11:59:56 UTC  CROP  P01 P01_c01.jpg scan_box=273,41,927,137 size=700x103
2026-12-03 11:59:56 UTC  CROP  P02 P02_c01.jpg scan_box=1244,75,1427,129 size=700x207
2026-12-03 11:59:57 UTC  CROP  P05 P05_c01.jpg scan_box=1141,190,1326,270 size=700x303
2026-12-03 11:59:57 UTC  CROP  P06 P06_c01.jpg scan_box=295,345,669,428 size=700x155
2026-12-03 11:59:57 UTC  CROP  P09 P09_c01.jpg scan_box=415,626,643,690 size=700x196
2026-12-03 11:59:57 UTC  CROP  P10 P10_c01.jpg scan_box=1267,620,1440,681 size=700x247
2026-12-03 11:59:57 UTC  CROP  P11 P11_c01.jpg scan_box=505,683,798,845 size=700x387
2026-12-03 11:59:57 UTC  CROP  P11 P11_c02.jpg scan_box=1067,683,1312,849 size=700x474
2026-12-03 11:59:58 UTC  CROP  P12 P12_c01.jpg scan_box=300,851,745,914 size=700x99
2026-12-03 11:59:58 UTC  CROP  P14 P14_c01.jpg scan_box=905,980,1262,1085 size=700x206
2026-12-03 11:59:58 UTC  CROP  P15 P15_c01.jpg scan_box=305,1122,600,1182 size=700x142
2026-12-03 11:59:58 UTC  CROP  P16 P16_c01.jpg scan_box=1080,1087,1380,1168 size=700x189
2026-12-03 11:59:58 UTC  CROP  P17 P17_c01.jpg scan_box=1212,1160,1360,1247 size=700x411
2026-12-03 11:59:58 UTC  CROP  P21 P21_c01.jpg scan_box=574,1417,869,1481 size=700x152
2026-12-03 11:59:58 UTC  CROP  P22 P22_c01.jpg scan_box=899,1413,983,1471 size=700x483
2026-12-03 11:59:59 UTC  CROP  P23 P23_c01.jpg scan_box=956,1352,1384,1475 size=700x201
2026-12-03 11:59:59 UTC  CROP  P24 P24_c01.jpg scan_box=309,1493,400,1577 size=700x646
2026-12-03 11:59:59 UTC  CROP  P25 P25_c01.jpg scan_box=541,1465,1201,1573 size=700x115 on=G03
2026-12-03 11:59:59 UTC  CROP  P26 P26_c01.jpg scan_box=514,1566,605,1623 size=700x438 on=G05
2026-12-03 11:59:59 UTC  CROP  P27 P27_c01.jpg scan_box=971,1560,1109,1623 size=700x320 on=G05
2026-12-03 11:59:59 UTC  CROP  P28 P28_c01.jpg scan_box=503,1650,580,1722 size=700x655
2026-12-03 12:00:00 UTC  CROP  P29 P29_c01.jpg scan_box=663,1616,776,1719 size=700x638
2026-12-03 12:00:00 UTC  CROP  P30 P30_c01.jpg scan_box=1067,1711,1160,1783 size=700x542
2026-12-03 12:00:00 UTC  CROP  P31 P31_c01.jpg scan_box=332,1796,649,1926 size=700x287
2026-12-03 12:00:00 UTC  CROP  P31 P31_c02.jpg scan_box=646,1781,1092,1907 size=700x198
2026-12-03 12:00:00 UTC  CROP  P31 P31_c03.jpg scan_box=1098,1811,1258,1898 size=700x381
2026-12-03 12:00:00 UTC  CROP  P35 P35_c01.jpg scan_box=493,2003,776,2084 size=700x200 on=G06
2026-12-03 12:01:47 UTC  READINGS  places=25 letters=48 seen_sha256=d881fce69c0483b9cdd514c4341b307524fa57eb914a03f25d96826d4f164e25
2026-12-03 12:04:06 UTC  CROP  X02 X02_c01.jpg scan_box=319,992,745,1092 size=700x164 on=G02
2026-12-03 12:04:55 UTC  CROP  X03 X03_c01.jpg scan_box=887,985,1373,1092 size=700x154 on=G03
2026-12-03 12:06:29 UTC  APPLY  places=25 changed=25 page_sha256=8cd455b87cfeeafed458fb67f24c7c3f1b4eb0b4ca3d2964ae2e49b75430d65d answers_sha256=daa336cf3aaeccfa0b301425bd343545325634341598aaab12969a9aac0d6c05 unknown_commands=0
2026-12-03 12:06:29 UTC  DONE  all conditions hold
```
