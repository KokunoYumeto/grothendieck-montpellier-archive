# How the run worked: Q161x2_09_161-2_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_09_161-2_083

Page: cote 161-2, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 22 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 20 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:53 UTC  PLACES  places=32 pictures=8 his=0 placed_by_map=43
2026-12-02 08:34:28 UTC  CROP  P01 P01_c01.jpg scan_box=637,69,704,125 size=700x585
2026-12-02 08:34:29 UTC  CROP  P02 P02_c01.jpg scan_box=378,150,550,235 size=700x346
2026-12-02 08:34:29 UTC  CROP  P02 P02_c02.jpg scan_box=553,110,767,176 size=700x216
2026-12-02 08:34:29 UTC  CROP  P03 P03_c01.jpg scan_box=168,228,441,331 size=700x264
2026-12-02 08:34:29 UTC  CROP  P07 P07_c01.jpg scan_box=123,492,495,573 size=700x152
2026-12-02 08:34:29 UTC  CROP  P08 P08_c01.jpg scan_box=223,580,414,652 size=700x264
2026-12-02 08:34:29 UTC  CROP  P09 P09_c01.jpg scan_box=379,704,453,768 size=700x605
2026-12-02 08:34:30 UTC  CROP  P09 P09_c02.jpg scan_box=1012,705,1087,764 size=700x551
2026-12-02 08:34:30 UTC  CROP  P10 P10_c01.jpg scan_box=1079,652,1265,709 size=700x215
2026-12-02 08:34:30 UTC  CROP  P11 P11_c01.jpg scan_box=1171,834,1623,909 size=700x116
2026-12-02 08:34:30 UTC  CROP  P12 P12_c01.jpg scan_box=1255,913,1410,1010 size=700x438
2026-12-02 08:34:30 UTC  CROP  P15 P15_c01.jpg scan_box=1161,1018,1451,1130 size=700x270
2026-12-02 08:34:30 UTC  CROP  P16 P16_c01.jpg scan_box=700,1183,996,1269 size=700x203
2026-12-02 08:34:31 UTC  CROP  P18 P18_c01.jpg scan_box=203,1428,325,1489 size=700x350 on=G06
2026-12-02 08:34:31 UTC  CROP  P19 P19_c01.jpg scan_box=515,1356,1086,1446 size=700x110
2026-12-02 08:34:31 UTC  CROP  P20 P20_c01.jpg scan_box=936,1415,1149,1490 size=700x246
2026-12-02 08:34:31 UTC  CROP  P21 P21_c01.jpg scan_box=197,1471,330,1531 size=700x316
2026-12-02 08:34:31 UTC  CROP  P22 P22_c01.jpg scan_box=543,1463,746,1518 size=700x190
2026-12-02 08:34:31 UTC  CROP  P23 P23_c01.jpg scan_box=701,1492,1143,1593 size=700x160
2026-12-02 08:35:33 UTC  CROP  P24 P24_c01.jpg scan_box=325,1603,716,1703 size=700x179
2026-12-02 08:35:33 UTC  CROP  P25 P25_c01.jpg scan_box=793,1632,862,1687 size=700x558
2026-12-02 08:35:34 UTC  CROP  P28 P28_c01.jpg scan_box=691,1708,991,1789 size=700x189
2026-12-02 08:35:34 UTC  CROP  P29 P29_c01.jpg scan_box=221,1818,680,1894 size=700x116
2026-12-02 08:35:34 UTC  CROP  P30 P30_c01.jpg scan_box=1154,1758,1355,1872 size=700x397
2026-12-02 08:35:34 UTC  CROP  P32 P32_c01.jpg scan_box=700,1889,791,1937 size=700x369
2026-12-02 08:35:35 UTC  CROP  P34 P34_c01.jpg scan_box=1316,1884,1442,1939 size=700x306
2026-12-02 08:35:35 UTC  CROP  P37 P37_c01.jpg scan_box=393,2024,458,2080 size=700x603
2026-12-02 08:35:35 UTC  CROP  P38 P38_c01.jpg scan_box=573,2021,814,2079 size=700x168
2026-12-02 08:35:36 UTC  CROP  P39 P39_c01.jpg scan_box=1300,2007,1510,2090 size=700x277
2026-12-02 08:35:36 UTC  CROP  P40 P40_c01.jpg scan_box=1525,2021,1624,2079 size=700x410
2026-12-02 08:35:36 UTC  CROP  P43 P43_c01.jpg scan_box=1184,2091,1488,2154 size=700x145
2026-12-02 08:35:36 UTC  CROP  P44 P44_c01.jpg scan_box=1076,23,1699,92 size=700x78 on=G01
2026-12-02 08:35:37 UTC  CROP  P44 P44_c02.jpg scan_box=1151,83,1693,217 size=700x173 on=G01
2026-12-02 08:35:37 UTC  CROP  P05 P05_c01.jpg scan_box=181,413,332,479 size=700x306 on=G02
2026-12-02 08:35:37 UTC  CROP  X01 X01_c01.jpg scan_box=728,411,812,473 size=700x517 on=G02
2026-12-02 08:35:37 UTC  CROP  P24 P24_c02.jpg scan_box=656,1627,702,1698 size=454x700
2026-12-02 08:35:38 UTC  CROP  P39 P39_c02.jpg scan_box=845,2016,999,2080 size=700x291
2026-12-02 08:36:45 UTC  READINGS  places=32 letters=64 seen_sha256=5fe007c7702fa0bcca29dcb4a6391cd563446bc45797814c195ae4083ffe677f
2026-12-02 08:39:06 UTC  CROP  X01 X01_c02.jpg scan_box=1093,1407,1171,1488 size=674x700 on=G06
2026-12-02 08:39:07 UTC  CROP  P01 P01_c02.jpg scan_box=466,21,561,127 size=627x700
2026-12-02 08:40:50 UTC  APPLY  places=32 changed=12 page_sha256=a136303caeff3f04123a9ed429baeac60379b24808af1f575c69107709ed680e answers_sha256=101d60cf5ee08f20ed98da60c07a2788ef40861464b4b9a6a0be9203d11a34a2 unknown_commands=0
2026-12-02 08:40:50 UTC  DONE  all conditions hold
2026-12-02 09:05:15 UTC  DONE  all conditions hold
```
