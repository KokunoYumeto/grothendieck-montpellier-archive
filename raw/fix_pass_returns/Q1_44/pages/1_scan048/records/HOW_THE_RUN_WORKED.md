# How the run worked: Q1_44_1_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_44_1_048

Page: cote 1, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:24 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=33
2026-12-02 08:40:02 UTC  CROP  P01 P01_c01.jpg scan_box=402,54,459,108 size=700x663
2026-12-02 08:40:03 UTC  CROP  P03 P03_c01.jpg scan_box=1193,35,1577,135 size=700x182
2026-12-02 08:40:03 UTC  CROP  P04 P04_c01.jpg scan_box=1132,126,1604,205 size=700x117
2026-12-02 08:40:03 UTC  CROP  P05 P05_c01.jpg scan_box=228,192,589,260 size=700x132
2026-12-02 08:40:03 UTC  CROP  P06 P06_c01.jpg scan_box=537,194,681,239 size=700x219
2026-12-02 08:40:03 UTC  CROP  P07 P07_c01.jpg scan_box=832,195,1143,250 size=700x124
2026-12-02 08:40:04 UTC  CROP  P08 P08_c01.jpg scan_box=448,272,782,349 size=700x161
2026-12-02 08:40:04 UTC  CROP  P08 P08_c02.jpg scan_box=869,271,1273,351 size=700x139
2026-12-02 08:40:04 UTC  CROP  P13 P13_c01.jpg scan_box=1331,434,1635,536 size=700x235
2026-12-02 08:40:04 UTC  CROP  P14 P14_c01.jpg scan_box=1366,742,1672,848 size=700x242
2026-12-02 08:40:04 UTC  CROP  P15 P15_c01.jpg scan_box=829,909,1159,1009 size=700x212
2026-12-02 08:40:04 UTC  CROP  P17 P17_c01.jpg scan_box=1095,1004,1152,1050 size=700x565
2026-12-02 08:40:05 UTC  CROP  P18 P18_c01.jpg scan_box=1178,1011,1288,1051 size=700x255
2026-12-02 08:40:05 UTC  CROP  P19 P19_c01.jpg scan_box=1091,1076,1158,1142 size=700x690
2026-12-02 08:40:05 UTC  CROP  P20 P20_c01.jpg scan_box=1214,1041,1537,1132 size=700x197
2026-12-02 08:40:05 UTC  CROP  P24 P24_c01.jpg scan_box=362,1244,981,1292 size=700x54
2026-12-02 08:40:05 UTC  CROP  P26 P26_c01.jpg scan_box=394,1368,608,1425 size=700x186
2026-12-02 08:40:06 UTC  CROP  P27 P27_c01.jpg scan_box=828,1368,1081,1419 size=700x141
2026-12-02 08:40:06 UTC  CROP  P31 P31_c01.jpg scan_box=454,2061,522,2123 size=700x638
2026-12-02 08:40:06 UTC  CROP  P32 P32_c01.jpg scan_box=1243,2074,1385,2122 size=700x237
2026-12-02 08:40:06 UTC  CROP  P33 P33_c01.jpg scan_box=1442,2068,1664,2126 size=700x183
2026-12-02 08:41:22 UTC  READINGS  places=20 letters=40 seen_sha256=69bf327796c22dc9d0daaf2326087a6d67d7fecba7218a437dedc59cc106458d
2026-12-02 08:42:53 UTC  CROP  P14 P14_c02.jpg scan_box=1127,496,1578,593 size=700x151
2026-12-02 08:42:53 UTC  CROP  P20 P20_c02.jpg scan_box=689,1130,796,1173 size=700x281
2026-12-02 08:42:53 UTC  CROP  X01 X01_c01.jpg scan_box=1156,1443,1383,1559 size=700x358 on=G04
2026-12-02 08:42:53 UTC  CROP  X02 X02_c01.jpg scan_box=1148,364,1251,429 size=700x442 on=G01
2026-12-02 08:44:55 UTC  APPLY  places=20 changed=9 page_sha256=2d07bcf1174b5f41536904e54cfdd0182e405dee6cf9480d0b7e7ea6e94e08b3 answers_sha256=3a582315832a32c1a062169f0e41df1d0e2fd5a8319b41001b0735a7b4e3883d unknown_commands=0
2026-12-02 08:44:55 UTC  DONE  all conditions hold
2026-12-02 08:59:49 UTC  DONE  all conditions hold
```
