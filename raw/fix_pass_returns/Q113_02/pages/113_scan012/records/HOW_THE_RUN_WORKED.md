# How the run worked: Q113_02_113_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q113_02_113_012

Page: cote 113, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 17 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 8 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:43 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=28
2026-12-02 08:25:06 UTC  CROP  P02 P02_c01.jpg scan_box=1609,177,1932,291 size=700x247
2026-12-02 08:25:06 UTC  CROP  P02 P02_c02.jpg scan_box=1969,174,2155,311 size=700x516
2026-12-02 08:25:06 UTC  CROP  P04 P04_c01.jpg scan_box=554,299,678,434 size=643x700
2026-12-02 08:25:06 UTC  CROP  P05 P05_c01.jpg scan_box=982,291,1515,456 size=700x217
2026-12-02 08:25:07 UTC  CROP  P06 P06_c01.jpg scan_box=1804,360,1895,430 size=700x538
2026-12-02 08:25:07 UTC  CROP  P07 P07_c01.jpg scan_box=312,469,633,640 size=700x373
2026-12-02 08:25:07 UTC  CROP  P07 P07_c02.jpg scan_box=1217,512,1697,627 size=700x168
2026-12-02 08:25:07 UTC  CROP  P08 P08_c01.jpg scan_box=1014,651,1421,752 size=700x174
2026-12-02 08:25:07 UTC  CROP  P09 P09_c01.jpg scan_box=299,830,431,937 size=700x567 on=G02
2026-12-02 08:25:07 UTC  CROP  P10 P10_c01.jpg scan_box=1131,794,1572,921 size=700x202
2026-12-02 08:25:08 UTC  CROP  P11 P11_c01.jpg scan_box=1592,800,2060,902 size=700x153
2026-12-02 08:25:08 UTC  CROP  P12 P12_c01.jpg scan_box=950,938,1474,1085 size=700x196 on=G02
2026-12-02 08:25:08 UTC  CROP  P13 P13_c01.jpg scan_box=1477,900,1657,1043 size=700x556 on=G02
2026-12-02 08:25:08 UTC  CROP  P15 P15_c01.jpg scan_box=667,1163,873,1292 size=700x438
2026-12-02 08:25:08 UTC  CROP  P16 P16_c01.jpg scan_box=1320,1135,1763,1289 size=700x243
2026-12-02 08:25:08 UTC  CROP  P17 P17_c01.jpg scan_box=673,1263,977,1374 size=700x256
2026-12-02 08:25:09 UTC  CROP  P18 P18_c01.jpg scan_box=842,1436,1139,1658 size=700x523
2026-12-02 08:25:09 UTC  CROP  P19 P19_c01.jpg scan_box=446,1661,741,1823 size=700x384
2026-12-02 08:25:09 UTC  CROP  P20 P20_c01.jpg scan_box=1082,1870,1389,2016 size=700x333
2026-12-02 08:25:09 UTC  CROP  P20 P20_c02.jpg scan_box=1400,2041,1903,2354 size=700x436
2026-12-02 08:25:09 UTC  CROP  P22 P22_c01.jpg scan_box=493,2401,928,2564 size=700x262
2026-12-02 08:25:09 UTC  CROP  P23 P23_c01.jpg scan_box=1227,2545,1480,2714 size=700x468
2026-12-02 08:25:10 UTC  CROP  P25 P25_c01.jpg scan_box=1000,2716,1137,2821 size=700x536
2026-12-02 08:25:10 UTC  CROP  P26 P26_c01.jpg scan_box=745,2800,865,2910 size=700x642
2026-12-02 08:25:10 UTC  CROP  P28 P28_c01.jpg scan_box=1971,2797,2181,2918 size=700x403
2026-12-02 08:25:10 UTC  CROP  P31 P31_c01.jpg scan_box=1551,1433,2200,1570 size=700x148 on=G04
2026-12-02 08:25:10 UTC  CROP  P31 P31_c02.jpg scan_box=1558,1561,2202,1741 size=700x196 on=G04
2026-12-02 08:25:10 UTC  CROP  P32 P32_c01.jpg scan_box=5,2121,612,2552 size=700x497 on=page.jpg
2026-12-02 08:27:50 UTC  READINGS  places=25 letters=49 seen_sha256=9e580be72b8f73a45ea40330d60540656852677410f79551f81e54e4d69bd157
2026-12-02 08:29:44 UTC  CROP  P29 P29_c01.jpg scan_box=1793,641,2016,770 size=700x405 on=G01
2026-12-02 08:29:44 UTC  CROP  X01 X01_c01.jpg scan_box=478,805,868,948 size=700x257 on=G02
2026-12-02 08:29:44 UTC  CROP  X01 X01_c02.jpg scan_box=879,833,1002,908 size=700x427 on=G02
2026-12-02 08:29:44 UTC  CROP  X02 X02_c01.jpg scan_box=295,2736,506,2844 size=700x358 on=G06
2026-12-02 08:35:57 UTC  APPLY  places=25 changed=21 page_sha256=b014b2f248346a4ff7b6bb48cabcdaebcd788f98078f3452715171158ca1b01a answers_sha256=ea2dd99a3feb8fd5665b8a753fbc63937c4d8257fd3e44331feb4c5b0d2be6f9 unknown_commands=0
2026-12-02 08:35:58 UTC  DONE  all conditions hold
2026-12-02 09:01:57 UTC  APPLY  places=25 changed=21 page_sha256=b014b2f248346a4ff7b6bb48cabcdaebcd788f98078f3452715171158ca1b01a answers_sha256=90fbe13120f58da72313eb6b722aa0d1f0f415b380b32c7baaf716ce43550201 unknown_commands=0
2026-12-02 09:01:57 UTC  DONE  all conditions hold
2026-12-02 09:03:05 UTC  DONE  all conditions hold
```
