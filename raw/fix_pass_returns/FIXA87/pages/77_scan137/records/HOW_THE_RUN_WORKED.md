# How the run worked: FIXA87_77_137

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA87_77_137

Page: cote 77, scan 137. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:50:16 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=0
2026-12-01 10:50:34 UTC  CROP  P02 P02_c01.jpg scan_box=960,124,1402,233 size=700x173
2026-12-01 10:50:34 UTC  CROP  P03 P03_c01.jpg scan_box=270,278,372,378 size=700x686
2026-12-01 10:50:34 UTC  CROP  P04 P04_c01.jpg scan_box=606,280,762,370 size=700x404
2026-12-01 10:50:34 UTC  CROP  P05 P05_c01.jpg scan_box=1102,362,1265,452 size=700x387
2026-12-01 10:50:34 UTC  CROP  P06 P06_c01.jpg scan_box=687,467,949,567 size=700x267
2026-12-01 10:50:34 UTC  CROP  P07 P07_c01.jpg scan_box=1404,469,1512,567 size=700x635
2026-12-01 10:50:41 UTC  CROP  P09 P09_c01.jpg scan_box=987,557,1462,662 size=700x155
2026-12-01 10:50:41 UTC  CROP  P10 P10_c01.jpg scan_box=586,671,919,776 size=700x221
2026-12-01 10:50:41 UTC  CROP  P12 P12_c01.jpg scan_box=1372,773,1462,839 size=700x513
2026-12-01 10:50:42 UTC  CROP  P14 P14_c01.jpg scan_box=526,1226,807,1323 size=700x242
2026-12-01 10:50:42 UTC  CROP  P15 P15_c01.jpg scan_box=1095,1222,1297,1290 size=700x236
2026-12-01 10:50:42 UTC  CROP  P16 P16_c01.jpg scan_box=914,1296,1116,1376 size=700x277
2026-12-01 10:50:48 UTC  CROP  P19 P19_c01.jpg scan_box=1422,1507,1545,1581 size=700x421
2026-12-01 10:50:48 UTC  CROP  P20 P20_c01.jpg scan_box=574,1783,647,1844 size=700x585 on=G04
2026-12-01 10:50:49 UTC  CROP  P21 P21_c01.jpg scan_box=428,2019,633,2070 size=700x174 on=G05
2026-12-01 10:50:49 UTC  CROP  P22 P22_c01.jpg scan_box=1435,1984,1596,2048 size=700x278 on=G05
2026-12-01 10:50:49 UTC  CROP  P24 P24_c01.jpg scan_box=533,2168,580,2235 size=491x700
2026-12-01 10:50:49 UTC  CROP  P25 P25_c01.jpg scan_box=788,2148,1100,2234 size=700x193
2026-12-01 10:50:59 UTC  CROP  P26 P26_c01.jpg scan_box=295,2242,870,2342 size=700x122
2026-12-01 10:50:59 UTC  CROP  P26 P26_c02.jpg scan_box=800,2056,1227,2143 size=700x143
2026-12-01 10:50:59 UTC  CROP  P27 P27_c01.jpg scan_box=1128,2230,1469,2327 size=700x199
2026-12-01 10:50:59 UTC  CROP  P09 P09_c02.jpg scan_box=1257,555,1381,612 size=700x322
2026-12-01 10:50:59 UTC  CROP  P19 P19_c02.jpg scan_box=268,1430,427,1511 size=700x357
2026-12-01 10:50:59 UTC  CROP  P24 P24_c02.jpg scan_box=1254,1226,1321,1297 size=661x700 on=G03
2026-12-01 10:51:16 UTC  CROP  P13 P13_c01.jpg scan_box=256,1222,550,1307 size=700x202
2026-12-01 10:51:16 UTC  CROP  P17 P17_c01.jpg scan_box=474,1537,583,1596 size=700x379
2026-12-01 10:51:16 UTC  CROP  P23 P23_c01.jpg scan_box=286,2095,452,2174 size=700x333 on=G05
2026-12-01 10:51:16 UTC  CROP  P11 P11_c01.jpg scan_box=418,778,733,874 size=700x213
2026-12-01 10:51:16 UTC  CROP  P08 P08_c01.jpg scan_box=405,616,503,685 size=700x493
2026-12-01 10:51:16 UTC  CROP  P21 P21_c02.jpg scan_box=307,1984,640,2082 size=700x206 on=G05
2026-12-01 10:51:45 UTC  READINGS  places=27 letters=40 seen_sha256=1101a70556eafdc0f8b7df155b6491fb702396a46cda7e49f3b0311c042ebbd5
2026-12-01 10:52:11 UTC  CROP  P19 P19_c03.jpg scan_box=593,1633,720,1691 size=700x320
2026-12-01 10:52:11 UTC  CROP  P17 P17_c02.jpg scan_box=1263,1873,1448,1939 size=700x250 on=G04
2026-12-01 10:52:11 UTC  CROP  P16 P16_c02.jpg scan_box=501,1321,905,1393 size=700x125
2026-12-01 10:52:11 UTC  CROP  P14 P14_c02.jpg scan_box=499,1229,840,1308 size=700x162
2026-12-01 10:52:12 UTC  CROP  P20 P20_c02.jpg scan_box=1292,1518,1383,1569 size=700x392
2026-12-01 10:52:56 UTC  APPLY  places=27 changed=6 page_sha256=0cd10966e11205648c39b01c079507cbbf69063c7c27b3dcf57270cf7c9a7b6b answers_sha256=318012fc0ae5c313f9b4fd89cf8079cd4a2cf40a8030c896d4a09df8be621fd8 unknown_commands=0
2026-12-01 10:53:08 UTC  DONE  all conditions hold
2026-12-01 11:19:24 UTC  DONE  all conditions hold
```
