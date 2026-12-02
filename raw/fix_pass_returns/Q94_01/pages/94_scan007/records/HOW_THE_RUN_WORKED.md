# How the run worked: Q94_01_94_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_01_94_007

Page: cote 94, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 10 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 17 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:31 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=38
2026-12-02 11:47:16 UTC  CROP  P01 P01_c01.jpg scan_box=215,56,497,134 size=700x194
2026-12-02 11:47:16 UTC  CROP  P02 P02_c01.jpg scan_box=662,60,857,127 size=700x241
2026-12-02 11:47:16 UTC  CROP  P04 P04_c01.jpg scan_box=1044,106,1218,206 size=700x402
2026-12-02 11:47:16 UTC  CROP  P05 P05_c01.jpg scan_box=360,456,438,526 size=700x628
2026-12-02 11:47:16 UTC  CROP  P07 P07_c01.jpg scan_box=1227,442,1662,553 size=700x179
2026-12-02 11:47:17 UTC  CROP  P08 P08_c01.jpg scan_box=231,567,427,648 size=700x289
2026-12-02 11:47:17 UTC  CROP  P09 P09_c01.jpg scan_box=883,565,1014,628 size=700x337
2026-12-02 11:47:17 UTC  CROP  P12 P12_c01.jpg scan_box=787,729,1032,807 size=700x223
2026-12-02 11:47:17 UTC  CROP  P13 P13_c01.jpg scan_box=530,842,717,918 size=700x284
2026-12-02 11:47:17 UTC  CROP  P15 P15_c01.jpg scan_box=1204,757,1624,841 size=700x140
2026-12-02 11:47:17 UTC  CROP  P16 P16_c01.jpg scan_box=767,869,1023,923 size=700x148
2026-12-02 11:47:18 UTC  CROP  P17 P17_c01.jpg scan_box=261,1007,1063,1105 size=700x86
2026-12-02 11:47:18 UTC  CROP  P19 P19_c01.jpg scan_box=298,1100,623,1174 size=700x159
2026-12-02 11:47:18 UTC  CROP  P20 P20_c01.jpg scan_box=691,1086,830,1157 size=700x358
2026-12-02 11:47:18 UTC  CROP  P22 P22_c01.jpg scan_box=1161,1054,1465,1173 size=700x274
2026-12-02 11:47:18 UTC  CROP  P24 P24_c01.jpg scan_box=497,1287,737,1371 size=700x245
2026-12-02 11:47:18 UTC  CROP  P28 P28_c01.jpg scan_box=484,1404,986,1593 size=700x264
2026-12-02 11:47:19 UTC  CROP  P28 P28_c02.jpg scan_box=1037,1460,1424,1564 size=700x188
2026-12-02 11:47:19 UTC  CROP  P29 P29_c01.jpg scan_box=597,1574,811,1657 size=700x271
2026-12-02 11:47:19 UTC  CROP  P30 P30_c01.jpg scan_box=978,1584,1491,1666 size=700x112
2026-12-02 11:47:19 UTC  CROP  P31 P31_c01.jpg scan_box=1045,1683,1229,1815 size=700x502 on=G05
2026-12-02 11:47:20 UTC  CROP  P32 P32_c01.jpg scan_box=1549,1682,1673,1779 size=700x548 on=G05
2026-12-02 11:47:20 UTC  CROP  P33 P33_c01.jpg scan_box=296,1777,767,1874 size=700x144 on=G05
2026-12-02 11:47:20 UTC  CROP  P34 P34_c01.jpg scan_box=806,1851,1072,1914 size=700x166
2026-12-02 11:47:20 UTC  CROP  P37 P37_c01.jpg scan_box=970,1878,1595,1966 size=700x99
2026-12-02 11:47:20 UTC  CROP  P38 P38_c01.jpg scan_box=403,2071,758,2139 size=700x134
2026-12-02 11:47:21 UTC  CROP  P40 P40_c01.jpg scan_box=16,1634,247,1815 size=700x548 on=G05
2026-12-02 11:49:48 UTC  CROP  P15 P15_c02.jpg scan_box=1359,762,1463,827 size=700x438
2026-12-02 11:49:48 UTC  CROP  P21 P21_c01.jpg scan_box=1027,1019,1144,1148 size=635x700 on=G03
2026-12-02 11:49:49 UTC  CROP  P39 P39_c01.jpg scan_box=1409,1524,1664,1696 size=700x472 on=G05
2026-12-02 11:51:35 UTC  READINGS  places=29 letters=58 seen_sha256=f3cf204668b94145ee34248972e2d0b4efeea5ec2164fb6b2dd2e611eafc8637
2026-12-02 11:51:35 UTC  CROP  X01 X01_c01.jpg scan_box=1420,1468,1676,1703 size=700x643 on=G04
2026-12-02 11:55:29 UTC  CROP  P38 P38_c02.jpg scan_box=403,2071,519,2139 size=700x410
2026-12-02 11:59:21 UTC  APPLY  places=29 changed=10 page_sha256=2e93ef340d21cb620abc2d0866db1b6370522a8513b21ad28f0091249b9d22d0 answers_sha256=a9d578415b173ec0b5019898c6d6b3da538ca203a98a7590c5845a0bb9fcf3fd unknown_commands=2
2026-12-02 11:59:21 UTC  DONE  all conditions hold
2026-12-02 12:06:59 UTC  DONE  all conditions hold
```
