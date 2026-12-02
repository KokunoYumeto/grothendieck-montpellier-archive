# How the run worked: Q18_07_18_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_07_18_033

Page: cote 18, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 31 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 13 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 32 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 21 |
| kept, without a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:36 UTC  PLACES  places=38 pictures=7 his=0 placed_by_map=40
2026-12-02 08:12:30 UTC  CROP  P01 P01_c01.jpg scan_box=474,72,755,159 size=700x217
2026-12-02 08:12:30 UTC  CROP  P02 P02_c01.jpg scan_box=855,114,1070,194 size=700x260
2026-12-02 08:12:30 UTC  CROP  P03 P03_c01.jpg scan_box=1297,148,1545,189 size=700x116
2026-12-02 08:12:30 UTC  CROP  P05 P05_c01.jpg scan_box=1001,295,1187,369 size=700x278
2026-12-02 08:12:30 UTC  CROP  P06 P06_c01.jpg scan_box=1392,307,1465,368 size=700x585
2026-12-02 08:12:31 UTC  CROP  P07 P07_c01.jpg scan_box=877,400,969,460 size=700x457
2026-12-02 08:12:31 UTC  CROP  P08 P08_c01.jpg scan_box=1039,394,1159,464 size=700x408
2026-12-02 08:12:31 UTC  CROP  P09 P09_c01.jpg scan_box=230,482,489,551 size=700x186 on=G02
2026-12-02 08:12:31 UTC  CROP  P10 P10_c01.jpg scan_box=1256,463,1662,600 size=700x236
2026-12-02 08:12:31 UTC  CROP  P10 P10_c02.jpg scan_box=284,531,705,601 size=700x116
2026-12-02 08:12:31 UTC  CROP  P10 P10_c03.jpg scan_box=693,521,1065,606 size=700x160
2026-12-02 08:12:32 UTC  CROP  P10 P10_c04.jpg scan_box=1061,542,1663,652 size=700x128
2026-12-02 08:12:32 UTC  CROP  P11 P11_c01.jpg scan_box=321,651,433,719 size=700x425
2026-12-02 08:12:32 UTC  CROP  P12 P12_c01.jpg scan_box=868,648,1058,721 size=700x269
2026-12-02 08:12:32 UTC  CROP  P13 P13_c01.jpg scan_box=241,732,541,828 size=700x224
2026-12-02 08:12:32 UTC  CROP  P19 P19_c01.jpg scan_box=1463,1048,1621,1115 size=700x297
2026-12-02 08:12:32 UTC  CROP  P20 P20_c01.jpg scan_box=709,1175,993,1233 size=700x143
2026-12-02 08:12:32 UTC  CROP  P23 P23_c01.jpg scan_box=805,1332,1237,1415 size=700x134
2026-12-02 08:12:33 UTC  CROP  P24 P24_c01.jpg scan_box=1416,1300,1635,1407 size=700x342
2026-12-02 08:12:33 UTC  CROP  P26 P26_c01.jpg scan_box=1012,1420,1364,1492 size=700x143
2026-12-02 08:12:33 UTC  CROP  P27 P27_c01.jpg scan_box=294,1535,363,1575 size=700x406
2026-12-02 08:12:33 UTC  CROP  P28 P28_c01.jpg scan_box=867,1503,996,1577 size=700x402
2026-12-02 08:12:33 UTC  CROP  P29 P29_c01.jpg scan_box=282,1600,598,1677 size=700x171
2026-12-02 08:12:33 UTC  CROP  P31 P31_c01.jpg scan_box=1079,1672,1197,1743 size=700x421
2026-12-02 08:12:33 UTC  CROP  P32 P32_c01.jpg scan_box=1243,1677,1445,1766 size=700x308
2026-12-02 08:12:33 UTC  CROP  P33 P33_c01.jpg scan_box=1475,1749,1627,1797 size=700x221
2026-12-02 08:12:34 UTC  CROP  P35 P35_c01.jpg scan_box=938,1847,1031,1912 size=700x489
2026-12-02 08:12:34 UTC  CROP  P37 P37_c01.jpg scan_box=856,1964,1027,2021 size=700x233
2026-12-02 08:12:34 UTC  CROP  P38 P38_c01.jpg scan_box=1540,1969,1612,2050 size=622x700
2026-12-02 08:12:34 UTC  CROP  P40 P40_c01.jpg scan_box=846,2026,940,2087 size=700x454
2026-12-02 08:12:34 UTC  CROP  P40 P40_c02.jpg scan_box=1268,2035,1427,2105 size=700x308
2026-12-02 08:12:34 UTC  CROP  P42 P42_c01.jpg scan_box=40,2048,119,2112 size=700x567 on=G07
2026-12-02 08:14:25 UTC  READINGS  places=38 letters=73 seen_sha256=a7e89c13a31cc8837d6a55d5517f6059f2c34a8fdcebf13c9536fc7de92a980f
2026-12-02 08:15:20 UTC  CROP  P10 P10_c05.jpg scan_box=530,573,1059,642 size=700x91
2026-12-02 08:15:20 UTC  CROP  P10 P10_c06.jpg scan_box=1040,585,1663,692 size=700x120
2026-12-02 08:15:20 UTC  CROP  P13 P13_c02.jpg scan_box=1151,646,1575,717 size=700x117
2026-12-02 08:15:21 UTC  CROP  P42 P42_c02.jpg scan_box=1260,458,1662,536 size=700x136 on=G02
2026-12-02 08:17:47 UTC  APPLY  places=38 changed=7 page_sha256=af7d3489f32061ae2905d9a586266aac416166d5b7183cdbde0f47e1025bc343 answers_sha256=fb532c4c69cf91a887c2f120f58fa5d241a222e448c7abdbf5edb81a504f0cb7 unknown_commands=0
2026-12-02 08:17:48 UTC  DONE  all conditions hold
2026-12-02 08:47:48 UTC  APPLY  places=38 changed=7 page_sha256=af7d3489f32061ae2905d9a586266aac416166d5b7183cdbde0f47e1025bc343 answers_sha256=3af2706e81ef197edf99a81245b77bc043ce4c3f4088496c3c6bc77534f11240 unknown_commands=0
2026-12-02 08:47:48 UTC  DONE  all conditions hold
2026-12-02 08:55:04 UTC  DONE  all conditions hold
```
