# How the run worked: Q161x2_02_161-2_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_02_161-2_044

Page: cote 161-2, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 10:29:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:43 UTC  PLACES  places=24 pictures=9 his=0 placed_by_map=32
2026-12-02 08:43:28 UTC  CROP  P01 P01_c01.jpg scan_box=590,63,758,108 size=700x188
2026-12-02 08:43:28 UTC  CROP  P02 P02_c01.jpg scan_box=1075,19,1335,132 size=700x304
2026-12-02 08:43:28 UTC  CROP  P05 P05_c01.jpg scan_box=982,210,1072,263 size=700x412
2026-12-02 08:43:28 UTC  CROP  P06 P06_c01.jpg scan_box=732,317,932,385 size=700x238
2026-12-02 08:43:29 UTC  CROP  P07 P07_c01.jpg scan_box=980,329,1173,370 size=700x149
2026-12-02 08:43:29 UTC  CROP  P08 P08_c01.jpg scan_box=360,405,456,456 size=700x372
2026-12-02 08:43:29 UTC  CROP  P09 P09_c01.jpg scan_box=687,402,781,470 size=700x506
2026-12-02 08:43:29 UTC  CROP  P10 P10_c01.jpg scan_box=265,459,508,568 size=700x314
2026-12-02 08:43:29 UTC  CROP  P14 P14_c01.jpg scan_box=731,633,1095,691 size=700x112
2026-12-02 08:43:30 UTC  CROP  P15 P15_c01.jpg scan_box=1114,653,1362,701 size=700x135
2026-12-02 08:43:30 UTC  CROP  P17 P17_c01.jpg scan_box=880,669,1118,733 size=700x188
2026-12-02 08:43:30 UTC  CROP  P18 P18_c01.jpg scan_box=1091,724,1182,770 size=700x354
2026-12-02 08:43:30 UTC  CROP  P21 P21_c01.jpg scan_box=104,915,265,990 size=700x326
2026-12-02 08:43:30 UTC  CROP  P22 P22_c01.jpg scan_box=551,930,654,970 size=700x272
2026-12-02 08:43:31 UTC  CROP  P23 P23_c01.jpg scan_box=125,975,201,1096 size=440x700
2026-12-02 08:43:31 UTC  CROP  P24 P24_c01.jpg scan_box=729,970,1157,1134 size=700x268
2026-12-02 08:43:31 UTC  CROP  P26 P26_c01.jpg scan_box=997,1122,1297,1169 size=700x110
2026-12-02 08:43:31 UTC  CROP  P27 P27_c01.jpg scan_box=532,1158,677,1205 size=700x227
2026-12-02 08:43:31 UTC  CROP  P28 P28_c01.jpg scan_box=780,1164,1219,1217 size=700x85
2026-12-02 08:43:32 UTC  CROP  P30 P30_c01.jpg scan_box=623,1289,813,1360 size=700x262
2026-12-02 08:43:32 UTC  CROP  P31 P31_c01.jpg scan_box=670,1354,869,1421 size=700x236
2026-12-02 08:43:32 UTC  CROP  P31 P31_c02.jpg scan_box=373,1395,565,1469 size=700x270
2026-12-02 08:43:32 UTC  CROP  P32 P32_c01.jpg scan_box=576,1504,1040,1572 size=700x103
2026-12-02 08:43:32 UTC  CROP  P32 P32_c02.jpg scan_box=650,1624,1274,1690 size=700x74
2026-12-02 08:43:33 UTC  CROP  P33 P33_c01.jpg scan_box=87,727,450,925 size=700x382
2026-12-02 08:43:33 UTC  CROP  P34 P34_c01.jpg scan_box=212,624,474,729 size=700x281
2026-12-02 08:44:48 UTC  READINGS  places=24 letters=48 seen_sha256=281947fa0342f83cd2523c0f018cec2ed49fbc6b4fce5667d33c079d0c679d88
2026-12-02 08:46:24 UTC  CROP  P24 P24_c02.jpg scan_box=957,1082,1145,1156 size=700x276 on=G06
2026-12-02 08:46:24 UTC  CROP  P28 P28_c02.jpg scan_box=978,1164,1078,1214 size=700x350
2026-12-02 08:46:24 UTC  CROP  P32 P32_c03.jpg scan_box=901,1556,1330,1603 size=700x77
2026-12-02 08:46:24 UTC  CROP  P32 P32_c04.jpg scan_box=562,1689,1349,1749 size=700x53
2026-12-02 08:48:50 UTC  APPLY  places=24 changed=9 page_sha256=d6242c5f3268af99aef87d986c2c4296c231d5707c8d6ab0a002b416db130ebb answers_sha256=891330e625014cb1601ae76ee7434f14fe088cf5ba940beb9f9a2062677cc4cc unknown_commands=0
2026-12-02 08:48:50 UTC  DONE  all conditions hold
2026-12-02 10:29:07 UTC  DONE  all conditions hold
```
