# How the run worked: Q161x2_03_161-2_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_03_161-2_049

Page: cote 161-2, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 08:50:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 8 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 21 |
| low | 6 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 22 |
| kept, without a close-up | 2 |

Changed without a close-up: P45 (none (G05 x1.00)).

## The log

```
2026-12-02 08:10:27 UTC  PLACES  places=39 pictures=7 his=0 placed_by_map=56
2026-12-02 08:12:24 UTC  CROP  P01 P01_c01.jpg scan_box=1120,14,1289,58 size=700x182
2026-12-02 08:12:25 UTC  CROP  P02 P02_c01.jpg scan_box=296,56,427,106 size=700x267
2026-12-02 08:12:25 UTC  CROP  P03 P03_c01.jpg scan_box=678,35,771,110 size=700x565
2026-12-02 08:12:25 UTC  CROP  P04 P04_c01.jpg scan_box=793,53,896,106 size=700x360
2026-12-02 08:12:25 UTC  CROP  P07 P07_c01.jpg scan_box=465,140,544,184 size=700x390
2026-12-02 08:12:25 UTC  CROP  P08 P08_c01.jpg scan_box=573,137,688,181 size=700x268
2026-12-02 08:12:25 UTC  CROP  P09 P09_c01.jpg scan_box=1173,143,1324,190 size=700x218
2026-12-02 08:12:25 UTC  CROP  P12 P12_c01.jpg scan_box=224,222,319,269 size=700x346
2026-12-02 08:12:26 UTC  CROP  P16 P16_c01.jpg scan_box=445,331,803,379 size=700x94
2026-12-02 08:12:26 UTC  CROP  P17 P17_c01.jpg scan_box=970,331,1331,382 size=700x99
2026-12-02 08:12:26 UTC  CROP  P19 P19_c01.jpg scan_box=499,369,620,419 size=700x289
2026-12-02 08:12:26 UTC  CROP  P21 P21_c01.jpg scan_box=903,369,1235,420 size=700x108
2026-12-02 08:12:26 UTC  CROP  P22 P22_c01.jpg scan_box=375,410,556,464 size=700x209
2026-12-02 08:12:26 UTC  CROP  P23 P23_c01.jpg scan_box=994,412,1141,461 size=700x233
2026-12-02 08:12:26 UTC  CROP  P24 P24_c01.jpg scan_box=492,453,710,510 size=700x183
2026-12-02 08:12:26 UTC  CROP  P25 P25_c01.jpg scan_box=925,450,1160,512 size=700x185
2026-12-02 08:12:27 UTC  CROP  P26 P26_c01.jpg scan_box=884,545,964,595 size=700x438
2026-12-02 08:12:27 UTC  CROP  P29 P29_c01.jpg scan_box=1197,591,1293,640 size=700x357
2026-12-02 08:12:27 UTC  CROP  P30 P30_c01.jpg scan_box=812,687,1018,744 size=700x194
2026-12-02 08:12:27 UTC  CROP  P32 P32_c01.jpg scan_box=809,733,1100,795 size=700x149
2026-12-02 08:12:27 UTC  CROP  P33 P33_c01.jpg scan_box=963,778,1089,819 size=700x228
2026-12-02 08:12:28 UTC  CROP  P34 P34_c01.jpg scan_box=389,805,609,865 size=700x191
2026-12-02 08:12:28 UTC  CROP  P35 P35_c01.jpg scan_box=448,864,632,922 size=700x221
2026-12-02 08:12:28 UTC  CROP  P36 P36_c01.jpg scan_box=322,916,558,975 size=700x175
2026-12-02 08:12:28 UTC  CROP  P37 P37_c01.jpg scan_box=990,1032,1134,1085 size=700x258
2026-12-02 08:12:28 UTC  CROP  P42 P42_c01.jpg scan_box=1094,1144,1310,1218 size=700x240
2026-12-02 08:12:28 UTC  CROP  P46 P46_c01.jpg scan_box=909,1334,1118,1389 size=700x184
2026-12-02 08:12:29 UTC  CROP  P47 P47_c01.jpg scan_box=1074,1332,1232,1385 size=700x235
2026-12-02 08:12:29 UTC  CROP  P49 P49_c01.jpg scan_box=702,1349,1259,1449 size=700x126
2026-12-02 08:12:29 UTC  CROP  P50 P50_c01.jpg scan_box=201,1413,343,1461 size=700x237
2026-12-02 08:12:29 UTC  CROP  P51 P51_c01.jpg scan_box=866,1418,1043,1464 size=700x182
2026-12-02 08:12:29 UTC  CROP  P52 P52_c01.jpg scan_box=319,1464,443,1530 size=700x373
2026-12-02 08:12:29 UTC  CROP  P55 P55_c01.jpg scan_box=644,1503,968,1565 size=700x134 on=G06
2026-12-02 08:12:29 UTC  CROP  P57 P57_c01.jpg scan_box=31,15,309,338 size=602x700 on=page.jpg
2026-12-02 08:12:29 UTC  CROP  P57 P57_c02.jpg scan_box=3,231,234,588 size=453x700 on=page.jpg
2026-12-02 08:12:30 UTC  CROP  P59 P59_c01.jpg scan_box=896,1594,1355,1750 size=700x238 on=G06
2026-12-02 08:12:30 UTC  CROP  P60 P60_c01.jpg scan_box=78,1676,149,1746 size=700x690 on=G07
2026-12-02 08:13:32 UTC  CROP  P26 P26_c02.jpg scan_box=932,540,1015,587 size=700x396
2026-12-02 08:13:32 UTC  CROP  P22 P22_c02.jpg scan_box=581,410,724,458 size=700x235
2026-12-02 08:13:33 UTC  CROP  P51 P51_c02.jpg scan_box=1057,1405,1225,1461 size=700x233
2026-12-02 08:13:33 UTC  CROP  P59 P59_c02.jpg scan_box=701,1585,1068,1663 size=700x149 on=G06
2026-12-02 08:14:28 UTC  READINGS  places=39 letters=76 seen_sha256=706b95c280862e498e5483ad046dfc04bbfb8879ee1fdef4ae576b40a6681e28
2026-12-02 08:17:33 UTC  CROP  X01 X01_c01.jpg scan_box=204,1416,483,1472 size=700x141 on=G06
2026-12-02 08:19:12 UTC  APPLY  places=39 changed=16 page_sha256=07a95ba17a2ce21dff5724a450b51ca933ba79f4499f20b386bb2c01b36436d8 answers_sha256=c6b54fc218aa3d02c59235e2e7a86e7b62667a652db96ad437c06594d50384c7 unknown_commands=0
2026-12-02 08:19:12 UTC  DONE  all conditions hold
2026-12-02 08:50:15 UTC  DONE  all conditions hold
```
