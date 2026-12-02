# How the run worked: Q86_02_86_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_02_86_009

Page: cote 86, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 48 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 51 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

48 places listed.

| by choice | places |
|---|---|
| a letter | 37 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PLAIN | 4 |
| SENSE | 3 |
| STROKE | 35 |

| confidence | places |
|---|---|
| high | 37 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 38 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:21 UTC  PLACES  places=48 pictures=4 his=0 placed_by_map=16
2026-12-02 09:11:38 UTC  CROP  P01 P01_c01.jpg scan_box=128,91,321,297 size=656x700
2026-12-02 09:11:38 UTC  CROP  P02 P02_c01.jpg scan_box=157,164,223,227 size=700x668
2026-12-02 09:11:38 UTC  CROP  P03 P03_c01.jpg scan_box=130,222,238,297 size=700x486
2026-12-02 09:11:38 UTC  CROP  P04 P04_c01.jpg scan_box=1023,94,1318,189 size=700x225
2026-12-02 09:11:39 UTC  CROP  P04 P04_c02.jpg scan_box=1317,95,1433,195 size=700x603
2026-12-02 09:11:39 UTC  CROP  P05 P05_c01.jpg scan_box=955,171,1225,278 size=700x277
2026-12-02 09:11:39 UTC  CROP  P05 P05_c02.jpg scan_box=954,275,1230,447 size=700x436
2026-12-02 09:11:39 UTC  CROP  P06 P06_c01.jpg scan_box=1222,209,1383,267 size=700x252
2026-12-02 09:11:39 UTC  CROP  P07 P07_c01.jpg scan_box=132,420,283,550 size=700x603
2026-12-02 09:11:39 UTC  CROP  P08 P08_c01.jpg scan_box=476,269,531,319 size=700x636
2026-12-02 09:11:39 UTC  CROP  P09 P09_c01.jpg scan_box=141,748,196,802 size=700x687 on=G03
2026-12-02 09:11:40 UTC  CROP  P10 P10_c01.jpg scan_box=793,771,859,844 size=633x700 on=G03
2026-12-02 09:11:40 UTC  CROP  P11 P11_c01.jpg scan_box=346,521,392,571 size=644x700
2026-12-02 09:11:40 UTC  CROP  P12 P12_c01.jpg scan_box=597,532,654,601 size=578x700
2026-12-02 09:11:40 UTC  CROP  P13 P13_c01.jpg scan_box=456,738,520,798 size=700x656 on=G03
2026-12-02 09:11:40 UTC  CROP  P14 P14_c01.jpg scan_box=490,498,551,551 size=700x608
2026-12-02 09:11:40 UTC  CROP  P15 P15_c01.jpg scan_box=363,631,405,682 size=576x700
2026-12-02 09:11:41 UTC  CROP  P16 P16_c01.jpg scan_box=574,636,627,688 size=700x687
2026-12-02 09:12:31 UTC  CROP  P17 P17_c01.jpg scan_box=881,430,1532,714 size=700x305
2026-12-02 09:12:31 UTC  CROP  P17 P17_c02.jpg scan_box=1091,703,1502,1041 size=700x576
2026-12-02 09:12:31 UTC  CROP  P19 P19_c01.jpg scan_box=296,1162,400,1222 size=700x404
2026-12-02 09:12:31 UTC  CROP  P20 P20_c01.jpg scan_box=502,1160,592,1238 size=700x607
2026-12-02 09:12:31 UTC  CROP  P21 P21_c01.jpg scan_box=292,1499,377,1572 size=700x601
2026-12-02 09:12:32 UTC  CROP  P22 P22_c01.jpg scan_box=473,1501,567,1570 size=700x514
2026-12-02 09:12:32 UTC  CROP  P23 P23_c01.jpg scan_box=391,1236,448,1294 size=688x700
2026-12-02 09:12:32 UTC  CROP  P24 P24_c01.jpg scan_box=398,1360,460,1426 size=658x700
2026-12-02 09:12:32 UTC  CROP  P25 P25_c01.jpg scan_box=322,1283,372,1342 size=593x700
2026-12-02 09:12:32 UTC  CROP  P26 P26_c01.jpg scan_box=486,1276,550,1343 size=669x700
2026-12-02 09:12:32 UTC  CROP  P28 P28_c01.jpg scan_box=1124,1181,1179,1238 size=675x700 on=G03
2026-12-02 09:12:33 UTC  CROP  P29 P29_c01.jpg scan_box=1138,1536,1195,1591 size=700x675 on=G03
2026-12-02 09:12:33 UTC  CROP  P30 P30_c01.jpg scan_box=927,1366,984,1424 size=688x700 on=G03
2026-12-02 09:12:33 UTC  CROP  P31 P31_c01.jpg scan_box=1291,1362,1344,1426 size=580x700 on=G03
2026-12-02 09:12:33 UTC  CROP  P32 P32_c01.jpg scan_box=908,1236,1086,1317 size=700x319 on=G03
2026-12-02 09:12:33 UTC  CROP  P33 P33_c01.jpg scan_box=1200,1246,1374,1320 size=700x298 on=G03
2026-12-02 09:12:33 UTC  CROP  P34 P34_c01.jpg scan_box=948,1482,1103,1607 size=700x565 on=G03
2026-12-02 09:12:33 UTC  CROP  P35 P35_c01.jpg scan_box=1198,1476,1379,1547 size=700x275 on=G03
2026-12-02 09:12:34 UTC  CROP  P36 P36_c01.jpg scan_box=1138,1058,1193,1116 size=664x700 on=G03
2026-12-02 09:12:34 UTC  CROP  P37 P37_c01.jpg scan_box=1140,1670,1198,1732 size=655x700 on=G03
2026-12-02 09:12:34 UTC  CROP  P39 P39_c01.jpg scan_box=1542,1257,1594,1312 size=662x700 on=G03
2026-12-02 09:12:34 UTC  CROP  P40 P40_c01.jpg scan_box=1542,1538,1594,1595 size=639x700 on=G03
2026-12-02 09:12:34 UTC  CROP  P41 P41_c01.jpg scan_box=1542,1082,1592,1139 size=614x700 on=G03
2026-12-02 09:12:34 UTC  CROP  P42 P42_c01.jpg scan_box=1546,1656,1603,1720 size=623x700 on=G03
2026-12-02 09:13:00 UTC  CROP  P42 P42_c02.jpg scan_box=1537,1598,1601,1653 size=700x602 on=G03
2026-12-02 09:13:00 UTC  CROP  P43 P43_c01.jpg scan_box=1329,1686,1639,1766 size=700x181
2026-12-02 09:13:00 UTC  CROP  P44 P44_c01.jpg scan_box=177,1689,730,1841 size=700x192
2026-12-02 09:13:01 UTC  CROP  P44 P44_c02.jpg scan_box=728,1674,1116,1808 size=700x242
2026-12-02 09:13:01 UTC  CROP  P45 P45_c01.jpg scan_box=747,1800,976,1910 size=700x336
2026-12-02 09:13:01 UTC  CROP  P47 P47_c01.jpg scan_box=1023,2012,1192,2122 size=700x456
2026-12-02 09:13:01 UTC  CROP  P49 P49_c01.jpg scan_box=217,1903,661,2126 size=700x352
2026-12-02 09:13:01 UTC  CROP  P49 P49_c02.jpg scan_box=222,2108,776,2347 size=700x302
2026-12-02 09:13:01 UTC  CROP  P50 P50_c01.jpg scan_box=847,2103,1351,2221 size=700x164
2026-12-02 09:14:43 UTC  READINGS  places=48 letters=95 seen_sha256=1ec42e6efa72c079065cf4b1130eca6d67f5c1512b7651416b6c2c0d68c656d2
2026-12-02 09:16:17 UTC  CROP  P17 P17_c03.jpg scan_box=1133,706,1235,786 size=700x549
2026-12-02 09:16:17 UTC  CROP  P44 P44_c03.jpg scan_box=873,1701,1025,1805 size=700x479
2026-12-02 09:19:38 UTC  APPLY  places=48 changed=7 page_sha256=6f004ba6b14c766da03811dab205a57e49d94711718ba62ccfd4c24853008996 answers_sha256=23cbfdc6b878b9844c0b28edf56af192c29c4ee98be99323e1ca68f6170952db unknown_commands=0
2026-12-02 09:19:38 UTC  DONE  all conditions hold
2026-12-02 09:44:58 UTC  DONE  all conditions hold
```
