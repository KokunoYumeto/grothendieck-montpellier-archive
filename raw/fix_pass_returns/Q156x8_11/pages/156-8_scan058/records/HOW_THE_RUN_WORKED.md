# How the run worked: Q156x8_11_156-8_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_11_156-8_058

Page: cote 156-8, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 14:44:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 8 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:28:31 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=25
2026-12-03 14:30:17 UTC  CROP  P01 P01_c01.jpg scan_box=1232,109,1402,213 size=700x428
2026-12-03 14:30:17 UTC  CROP  P02 P02_c01.jpg scan_box=342,246,533,302 size=700x205
2026-12-03 14:30:17 UTC  CROP  P03 P03_c01.jpg scan_box=1109,200,1344,312 size=700x334
2026-12-03 14:30:17 UTC  CROP  P04 P04_c01.jpg scan_box=337,394,749,480 size=700x146
2026-12-03 14:30:17 UTC  CROP  P06 P06_c01.jpg scan_box=531,467,1066,556 size=700x116
2026-12-03 14:30:18 UTC  CROP  P09 P09_c01.jpg scan_box=1198,697,1608,809 size=700x191
2026-12-03 14:30:18 UTC  CROP  P12 P12_c01.jpg scan_box=681,897,1147,971 size=700x111
2026-12-03 14:30:18 UTC  CROP  P12 P12_c02.jpg scan_box=1134,879,1610,981 size=700x150
2026-12-03 14:30:18 UTC  CROP  P13 P13_c01.jpg scan_box=337,1110,747,1192 size=700x140
2026-12-03 14:30:18 UTC  CROP  P14 P14_c01.jpg scan_box=333,1195,652,1282 size=700x191
2026-12-03 14:30:18 UTC  CROP  P15 P15_c01.jpg scan_box=682,1150,1392,1263 size=700x111
2026-12-03 14:30:18 UTC  CROP  P16 P16_c01.jpg scan_box=530,1297,767,1380 size=700x245
2026-12-03 14:30:19 UTC  CROP  P17 P17_c01.jpg scan_box=891,1229,1096,1330 size=700x345
2026-12-03 14:30:19 UTC  CROP  P18 P18_c01.jpg scan_box=1362,1229,1480,1307 size=700x463
2026-12-03 14:30:19 UTC  CROP  P20 P20_c01.jpg scan_box=357,1503,853,1621 size=700x167
2026-12-03 14:30:19 UTC  CROP  P21 P21_c01.jpg scan_box=1005,1456,1472,1564 size=700x162
2026-12-03 14:30:19 UTC  CROP  P22 P22_c01.jpg scan_box=1014,1570,1262,1650 size=700x226
2026-12-03 14:30:19 UTC  CROP  P23 P23_c01.jpg scan_box=930,1759,1156,1839 size=700x248
2026-12-03 14:30:19 UTC  CROP  P23 P23_c02.jpg scan_box=945,1852,1194,2019 size=700x469
2026-12-03 14:30:20 UTC  CROP  P24 P24_c01.jpg scan_box=1418,1993,1618,2079 size=700x301
2026-12-03 14:31:40 UTC  READINGS  places=18 letters=34 seen_sha256=0d63152fa77f1ac598e62a7f35ca8bcfe2bed3040dfa964965b495c3e2d75ae2
2026-12-03 14:33:05 UTC  CROP  P12 P12_c03.jpg scan_box=740,932,1287,1058 size=700x161 on=G03
2026-12-03 14:33:05 UTC  CROP  X01 X01_c01.jpg scan_box=1211,801,1477,914 size=700x297 on=G02
2026-12-03 14:34:21 UTC  CROP  X02 X02_c01.jpg scan_box=756,975,1171,1058 size=700x140 on=G03
2026-12-03 14:35:47 UTC  APPLY  places=18 changed=11 page_sha256=448015bb5825e4d9f823e2f2131fa6078accb063c12c332bcadffaab03793757 answers_sha256=fdcd921fb5ae687f2d5cd81a941c7088c66eb03da0aa6b660c56aa5be36c44d8 unknown_commands=0
2026-12-03 14:35:47 UTC  DONE  all conditions hold
2026-12-03 14:44:53 UTC  APPLY  places=18 changed=11 page_sha256=61db32ec0938d12e7824be270e64f4115558fefc34609ea8fd2767d4bd7e9dd2 answers_sha256=35967b46913a3dc9c6b32ed47d1bf15b1a8119eaf34acf629c6b4212bf1f729e unknown_commands=0
2026-12-03 14:44:53 UTC  DONE  all conditions hold
```
