# How the run worked: Q57_33_57_239

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_33_57_239

Page: cote 57, scan 239. Written by tools/done.py from out/progress.log, 2026-12-03 12:20:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 11 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:11:42 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=26
2026-12-03 12:13:29 UTC  CROP  P01 P01_c01.jpg scan_box=794,199,937,279 size=700x392
2026-12-03 12:13:29 UTC  CROP  P01 P01_c02.jpg scan_box=1136,203,1422,281 size=700x191
2026-12-03 12:13:29 UTC  CROP  P02 P02_c01.jpg scan_box=680,318,794,370 size=700x319
2026-12-03 12:13:29 UTC  CROP  P03 P03_c01.jpg scan_box=601,397,943,481 size=700x172
2026-12-03 12:13:29 UTC  CROP  P03 P03_c02.jpg scan_box=1154,393,1607,462 size=700x107
2026-12-03 12:13:29 UTC  CROP  P04 P04_c01.jpg scan_box=297,518,847,597 size=700x101 on=G02
2026-12-03 12:13:29 UTC  CROP  P06 P06_c01.jpg scan_box=284,592,744,710 size=700x180 on=G02
2026-12-03 12:13:30 UTC  CROP  P08 P08_c01.jpg scan_box=303,753,1089,823 size=700x62
2026-12-03 12:13:30 UTC  CROP  P10 P10_c01.jpg scan_box=850,922,959,1003 size=700x520
2026-12-03 12:13:30 UTC  CROP  P11 P11_c01.jpg scan_box=340,1029,892,1098 size=700x88
2026-12-03 12:13:30 UTC  CROP  P11 P11_c02.jpg scan_box=1228,977,1618,1069 size=700x165
2026-12-03 12:13:30 UTC  CROP  P13 P13_c01.jpg scan_box=596,1183,884,1279 size=700x233
2026-12-03 12:13:30 UTC  CROP  P14 P14_c01.jpg scan_box=947,1187,1536,1281 size=700x112
2026-12-03 12:13:30 UTC  CROP  P16 P16_c01.jpg scan_box=1405,1347,1646,1411 size=700x186
2026-12-03 12:13:30 UTC  CROP  P17 P17_c01.jpg scan_box=350,1409,476,1456 size=700x261
2026-12-03 12:13:31 UTC  CROP  P18 P18_c01.jpg scan_box=1417,1401,1646,1463 size=700x190
2026-12-03 12:13:31 UTC  CROP  P19 P19_c01.jpg scan_box=1254,1429,1475,1555 size=700x399
2026-12-03 12:13:31 UTC  CROP  P20 P20_c01.jpg scan_box=357,1599,571,1652 size=700x173 on=G05
2026-12-03 12:13:31 UTC  CROP  P21 P21_c01.jpg scan_box=528,1667,1110,1756 size=700x107
2026-12-03 12:13:31 UTC  CROP  P22 P22_c01.jpg scan_box=1440,1682,1555,1752 size=700x426
2026-12-03 12:13:31 UTC  CROP  P24 P24_c01.jpg scan_box=396,1929,533,2000 size=700x363
2026-12-03 12:13:32 UTC  CROP  P26 P26_c01.jpg scan_box=917,2059,1139,2123 size=700x202
2026-12-03 12:13:32 UTC  CROP  P27 P27_c01.jpg scan_box=365,79,597,169 size=700x272 on=G01
2026-12-03 12:13:32 UTC  CROP  P28 P28_c01.jpg scan_box=648,25,838,103 size=700x287 on=G01
2026-12-03 12:13:32 UTC  CROP  P29 P29_c01.jpg scan_box=857,22,1186,134 size=700x238 on=G01
2026-12-03 12:13:32 UTC  CROP  P30 P30_c01.jpg scan_box=1189,70,1666,159 size=700x131 on=G01
2026-12-03 12:13:32 UTC  CROP  P31 P31_c01.jpg scan_box=68,1058,274,1245 size=700x635 on=page.jpg
2026-12-03 12:13:32 UTC  CROP  P33 P33_c01.jpg scan_box=247,1496,396,1679 size=570x700 on=page.jpg
2026-12-03 12:15:27 UTC  CROP  P30 P30_c02.jpg scan_box=864,106,1158,166 size=700x143 on=G01
2026-12-03 12:16:05 UTC  READINGS  places=25 letters=42 seen_sha256=5d8e467035f13898865f3242a9711aa4abf1e45dbd85ce2cc434845d2a2380e2
2026-12-03 12:20:08 UTC  APPLY  places=25 changed=16 page_sha256=a384082cf04af03e79d1d1758cd7d675cec50debceb4456a30720973d2838575 answers_sha256=27e9d53bc613cf34abf047e025cd8aaa2447ed39af065cd83a77d377662a3114 unknown_commands=0
2026-12-03 12:20:08 UTC  DONE  all conditions hold
```
