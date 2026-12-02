# How the run worked: Q161x4_05_161-4_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_05_161-4_025

Page: cote 161-4, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 18 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:06:46 UTC  PLACES  places=30 pictures=7 his=0 placed_by_map=36
2026-12-02 09:08:23 UTC  CROP  P03 P03_c01.jpg scan_box=1103,71,1286,113 size=700x161
2026-12-02 09:08:23 UTC  CROP  P04 P04_c01.jpg scan_box=206,111,362,157 size=700x206
2026-12-02 09:08:23 UTC  CROP  P05 P05_c01.jpg scan_box=357,108,737,161 size=700x98
2026-12-02 09:08:23 UTC  CROP  P06 P06_c01.jpg scan_box=899,104,1039,167 size=700x315
2026-12-02 09:08:23 UTC  CROP  P07 P07_c01.jpg scan_box=258,149,755,216 size=700x94
2026-12-02 09:08:23 UTC  CROP  P08 P08_c01.jpg scan_box=324,211,583,275 size=700x173
2026-12-02 09:08:23 UTC  CROP  P10 P10_c01.jpg scan_box=623,257,673,310 size=660x700
2026-12-02 09:08:24 UTC  CROP  P11 P11_c01.jpg scan_box=667,255,712,312 size=553x700
2026-12-02 09:08:24 UTC  CROP  P14 P14_c01.jpg scan_box=1013,307,1173,401 size=700x411
2026-12-02 09:08:24 UTC  CROP  P16 P16_c01.jpg scan_box=295,453,523,550 size=700x298
2026-12-02 09:08:24 UTC  CROP  P19 P19_c01.jpg scan_box=230,604,270,663 size=475x700
2026-12-02 09:08:24 UTC  CROP  P20 P20_c01.jpg scan_box=422,811,1034,881 size=700x80
2026-12-02 09:08:24 UTC  CROP  P21 P21_c01.jpg scan_box=232,878,306,941 size=700x596
2026-12-02 09:08:24 UTC  CROP  P22 P22_c01.jpg scan_box=470,866,741,946 size=700x207
2026-12-02 09:08:25 UTC  CROP  P23 P23_c01.jpg scan_box=1231,858,1316,944 size=692x700
2026-12-02 09:08:25 UTC  CROP  P25 P25_c01.jpg scan_box=570,992,643,1052 size=700x575
2026-12-02 09:08:25 UTC  CROP  P27 P27_c01.jpg scan_box=33,1047,129,1148 size=665x700
2026-12-02 09:08:25 UTC  CROP  P28 P28_c01.jpg scan_box=237,1143,341,1187 size=700x296
2026-12-02 09:08:25 UTC  CROP  P29 P29_c01.jpg scan_box=924,1185,1236,1219 size=700x76
2026-12-02 09:08:25 UTC  CROP  P30 P30_c01.jpg scan_box=649,1300,785,1358 size=700x299
2026-12-02 09:08:26 UTC  CROP  P31 P31_c01.jpg scan_box=394,1411,572,1483 size=700x283
2026-12-02 09:08:26 UTC  CROP  P34 P34_c01.jpg scan_box=1070,1487,1180,1534 size=700x299
2026-12-02 09:08:26 UTC  CROP  P35 P35_c01.jpg scan_box=276,1542,553,1675 size=700x336
2026-12-02 09:08:26 UTC  CROP  P38 P38_c01.jpg scan_box=931,1213,1331,1381 size=700x294 on=G05
2026-12-02 09:08:26 UTC  CROP  P39 P39_c01.jpg scan_box=21,1398,223,1677 size=507x700
2026-12-02 09:09:26 UTC  CROP  P07 P07_c02.jpg scan_box=264,150,325,195 size=700x516
2026-12-02 09:09:26 UTC  CROP  P14 P14_c02.jpg scan_box=746,319,854,401 size=700x531
2026-12-02 09:09:26 UTC  CROP  P20 P20_c02.jpg scan_box=845,826,940,883 size=700x420
2026-12-02 09:09:27 UTC  CROP  P31 P31_c02.jpg scan_box=570,1385,1204,1468 size=700x92
2026-12-02 09:09:27 UTC  CROP  P39 P39_c02.jpg scan_box=21,1568,258,1765 size=700x582
2026-12-02 09:09:27 UTC  CROP  X01 X01_c01.jpg scan_box=465,1049,633,1094 size=700x188 on=G04
2026-12-02 09:11:11 UTC  READINGS  places=30 letters=60 seen_sha256=8bab7288d07a46805788492f8130e4dd27655f3d827f0f9372ae5a9f630170a1
2026-12-02 09:12:27 UTC  CROP  P09 P09_c01.jpg scan_box=539,208,906,261 size=700x101
2026-12-02 09:12:28 UTC  CROP  P22 P22_c02.jpg scan_box=401,1143,660,1195 size=700x141 on=G05
2026-12-02 09:12:28 UTC  CROP  P29 P29_c02.jpg scan_box=924,1179,1059,1221 size=700x218
2026-12-02 09:12:28 UTC  CROP  P38 P38_c02.jpg scan_box=1120,1293,1337,1383 size=700x290 on=G05
2026-12-02 09:12:28 UTC  CROP  P18 P18_c01.jpg scan_box=419,539,548,604 size=700x353
2026-12-02 09:12:28 UTC  CROP  P19 P19_c02.jpg scan_box=560,648,1143,709 size=700x73 on=G03
2026-12-02 09:15:21 UTC  APPLY  places=30 changed=8 page_sha256=e2c68b54919fe8b2990b4be2646a8be2d888c13b6d71476deb92614263cc08b4 answers_sha256=597e05a999f2e52aa0da4f6016d3d8d7a3c3357e50caacf12740c7d1c0fc0715 unknown_commands=0
2026-12-02 09:15:21 UTC  DONE  all conditions hold
2026-12-02 09:46:44 UTC  CROP  P40 P40_c01.jpg scan_box=974,1531,1308,1719 size=700x394 on=G06
2026-12-02 09:48:21 UTC  APPLY  places=30 changed=9 page_sha256=caf03c5444e86f838b6ada5f8aae9d1cf3c900894c424320cee74db003b9ae11 answers_sha256=6cecf8f4296f8a6132582fa0dc41aa78d840ff809682b12b22a29a86acdb981b unknown_commands=0
2026-12-02 09:48:21 UTC  DONE  all conditions hold
2026-12-02 09:51:07 UTC  DONE  all conditions hold
```
