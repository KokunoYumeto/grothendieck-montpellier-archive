# How the run worked: Q67_14_67_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_14_67_078

Page: cote 67, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:55 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=25
2026-12-02 11:48:32 UTC  CROP  P01 P01_c01.jpg scan_box=1093,302,1272,388 size=700x336
2026-12-02 11:48:32 UTC  CROP  P03 P03_c01.jpg scan_box=1246,640,1482,741 size=700x300
2026-12-02 11:48:32 UTC  CROP  P04 P04_c01.jpg scan_box=942,768,1191,846 size=700x219
2026-12-02 11:48:32 UTC  CROP  P06 P06_c01.jpg scan_box=799,834,1282,989 size=700x225
2026-12-02 11:48:32 UTC  CROP  P08 P08_c01.jpg scan_box=1185,1225,1523,1338 size=700x234
2026-12-02 11:48:33 UTC  CROP  P09 P09_c01.jpg scan_box=1128,1379,1254,1432 size=700x294
2026-12-02 11:48:33 UTC  CROP  P10 P10_c01.jpg scan_box=629,1477,840,1585 size=700x358
2026-12-02 11:48:33 UTC  CROP  P10 P10_c02.jpg scan_box=871,1468,1048,1593 size=700x494
2026-12-02 11:48:33 UTC  CROP  P11 P11_c01.jpg scan_box=266,1641,728,1754 size=700x171
2026-12-02 11:48:33 UTC  CROP  P12 P12_c01.jpg scan_box=1101,1633,1347,1708 size=700x213
2026-12-02 11:48:33 UTC  CROP  P13 P13_c01.jpg scan_box=527,1700,1062,1818 size=700x154
2026-12-02 11:48:34 UTC  CROP  P13 P13_c02.jpg scan_box=1060,1697,1439,1791 size=700x174
2026-12-02 11:48:34 UTC  CROP  P14 P14_c01.jpg scan_box=759,1820,970,1916 size=700x318
2026-12-02 11:48:34 UTC  CROP  P15 P15_c01.jpg scan_box=245,1939,363,2041 size=700x605
2026-12-02 11:48:34 UTC  CROP  P16 P16_c01.jpg scan_box=393,1946,641,2038 size=700x260
2026-12-02 11:48:34 UTC  CROP  P17 P17_c01.jpg scan_box=747,1921,1110,2017 size=700x185
2026-12-02 11:48:35 UTC  CROP  P20 P20_c01.jpg scan_box=1054,2030,1173,2100 size=700x412
2026-12-02 11:48:35 UTC  CROP  P24 P24_c01.jpg scan_box=1225,2114,1546,2206 size=700x201
2026-12-02 11:48:35 UTC  CROP  X01 X01_c01.jpg scan_box=1111,1467,1596,1581 size=700x165 on=G03
2026-12-02 11:48:35 UTC  CROP  X01 X01_c02.jpg scan_box=1114,1557,1641,1665 size=700x143 on=G03
2026-12-02 11:50:33 UTC  READINGS  places=22 letters=42 seen_sha256=4f8e2fbdfc40c73744494c8a3e7dba8422a9836bdea839d319254a49979123d4
2026-12-02 11:52:48 UTC  CROP  P07 P07_c01.jpg scan_box=1230,1133,1530,1208 size=700x175
2026-12-02 11:52:48 UTC  CROP  P18 P18_c01.jpg scan_box=626,2046,839,2142 size=700x315
2026-12-02 11:52:48 UTC  CROP  P23 P23_c01.jpg scan_box=901,2156,974,2209 size=700x508
2026-12-02 11:52:49 UTC  CROP  P25 P25_c01.jpg scan_box=416,2235,735,2309 size=700x162
2026-12-02 11:52:49 UTC  CROP  P13 P13_c03.jpg scan_box=1108,1734,1171,1786 size=700x578
2026-12-02 11:55:56 UTC  APPLY  places=22 changed=14 page_sha256=95e6c32cf6c84a88922e1eac4f4647f18dcc0f953ec2285935be782c908ab6fa answers_sha256=0d0bb6a7422f0503625a1a67e26803ab55be2e60cef595c73a78dabe2636b981 unknown_commands=0
2026-12-02 11:55:57 UTC  DONE  all conditions hold
2026-12-02 12:17:02 UTC  DONE  all conditions hold
```
