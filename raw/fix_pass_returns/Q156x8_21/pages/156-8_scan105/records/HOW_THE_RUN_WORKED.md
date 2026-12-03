# How the run worked: Q156x8_21_156-8_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_21_156-8_105

Page: cote 156-8, scan 105. Written by tools/done.py from out/progress.log, 2026-12-03 14:11:28 UTC.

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
| a letter | 11 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:02:12 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=23
2026-12-03 14:03:38 UTC  CROP  P03 P03_c01.jpg scan_box=827,277,945,362 size=700x504
2026-12-03 14:03:38 UTC  CROP  P04 P04_c01.jpg scan_box=507,364,725,475 size=700x356
2026-12-03 14:03:38 UTC  CROP  P05 P05_c01.jpg scan_box=512,469,914,584 size=700x200
2026-12-03 14:03:38 UTC  CROP  P06 P06_c01.jpg scan_box=594,612,719,705 size=700x521
2026-12-03 14:03:38 UTC  CROP  P07 P07_c01.jpg scan_box=872,582,1048,684 size=700x406
2026-12-03 14:03:39 UTC  CROP  P08 P08_c01.jpg scan_box=1346,601,1632,694 size=700x228
2026-12-03 14:03:39 UTC  CROP  P09 P09_c01.jpg scan_box=815,687,1332,792 size=700x142
2026-12-03 14:03:39 UTC  CROP  P10 P10_c01.jpg scan_box=1352,691,1625,778 size=700x223
2026-12-03 14:03:39 UTC  CROP  P11 P11_c01.jpg scan_box=1028,785,1157,836 size=700x277
2026-12-03 14:03:39 UTC  CROP  P12 P12_c01.jpg scan_box=1383,764,1479,816 size=700x379
2026-12-03 14:03:39 UTC  CROP  P13 P13_c01.jpg scan_box=1012,831,1127,897 size=700x402
2026-12-03 14:03:40 UTC  CROP  P15 P15_c01.jpg scan_box=851,874,1001,958 size=700x392
2026-12-03 14:03:40 UTC  CROP  P15 P15_c02.jpg scan_box=1101,931,1404,1026 size=700x219
2026-12-03 14:03:40 UTC  CROP  P17 P17_c01.jpg scan_box=525,1322,619,1418 size=685x700
2026-12-03 14:03:40 UTC  CROP  P18 P18_c01.jpg scan_box=722,1631,901,1793 size=700x634
2026-12-03 14:04:11 UTC  CROP  P19 P19_c01.jpg scan_box=305,1912,414,1992 size=700x514 on=M02
2026-12-03 14:04:11 UTC  CROP  P20 P20_c01.jpg scan_box=863,1827,1003,1936 size=700x545
2026-12-03 14:04:12 UTC  CROP  P21 P21_c01.jpg scan_box=1007,1787,1459,1894 size=700x166
2026-12-03 14:04:12 UTC  CROP  P22 P22_c01.jpg scan_box=1376,1797,1648,1965 size=700x432 on=page.jpg
2026-12-03 14:04:12 UTC  CROP  P23 P23_c01.jpg scan_box=532,1984,704,2223 size=504x700 on=M02
2026-12-03 14:04:12 UTC  CROP  P24 P24_c01.jpg scan_box=51,613,615,917 size=700x377 on=page.jpg
2026-12-03 14:04:12 UTC  CROP  P26 P26_c01.jpg scan_box=19,1387,603,1742 size=700x426 on=page.jpg
2026-12-03 14:04:12 UTC  CROP  P27 P27_c01.jpg scan_box=27,1714,611,2013 size=700x358 on=page.jpg
2026-12-03 14:04:13 UTC  CROP  P27 P27_c02.jpg scan_box=27,1921,583,2332 size=700x517 on=page.jpg
2026-12-03 14:06:03 UTC  READINGS  places=23 letters=44 seen_sha256=4040da9f45e1901cbdbd0ae21e8347619ec8416bc2c97301f683e3980e895b73
2026-12-03 14:07:36 UTC  CROP  P18 P18_c02.jpg scan_box=1086,1641,1273,1705 size=700x240 on=G05
2026-12-03 14:07:37 UTC  CROP  P26 P26_c02.jpg scan_box=39,1291,611,1615 size=700x397 on=page.jpg
2026-12-03 14:07:37 UTC  CROP  P27 P27_c03.jpg scan_box=31,1894,570,2078 size=700x239 on=M02
2026-12-03 14:07:37 UTC  CROP  X01 X01_c01.jpg scan_box=98,924,440,1013 size=700x182 on=M01
2026-12-03 14:11:27 UTC  APPLY  places=23 changed=10 page_sha256=d6bcc6576197adb3aa24a1a52642857993f105fc6ecec88d978bdbcf675e8f9d answers_sha256=403075f72ed0e8f39e00c3a8e3c3778eda351d1a40f7b23b8f4bf4862e61a5e4 unknown_commands=0
2026-12-03 14:11:28 UTC  DONE  all conditions hold
```
