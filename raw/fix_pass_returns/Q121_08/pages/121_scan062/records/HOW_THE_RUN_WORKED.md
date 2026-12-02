# How the run worked: Q121_08_121_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_08_121_062

Page: cote 121, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:45 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=27
2026-12-02 08:44:07 UTC  CROP  P02 P02_c01.jpg scan_box=524,112,594,192 size=612x700
2026-12-02 08:44:07 UTC  CROP  P03 P03_c01.jpg scan_box=590,128,707,187 size=700x353
2026-12-02 08:44:07 UTC  CROP  P05 P05_c01.jpg scan_box=801,194,964,248 size=700x232
2026-12-02 08:44:07 UTC  CROP  P06 P06_c01.jpg scan_box=671,258,972,330 size=700x167
2026-12-02 08:44:07 UTC  CROP  P07 P07_c01.jpg scan_box=1294,275,1518,325 size=700x156
2026-12-02 08:44:07 UTC  CROP  P08 P08_c01.jpg scan_box=523,341,796,422 size=700x208
2026-12-02 08:44:07 UTC  CROP  P09 P09_c01.jpg scan_box=834,330,1021,392 size=700x232
2026-12-02 08:44:08 UTC  CROP  P10 P10_c01.jpg scan_box=445,390,502,444 size=700x663
2026-12-02 08:44:08 UTC  CROP  P11 P11_c01.jpg scan_box=491,389,557,447 size=700x615
2026-12-02 08:44:08 UTC  CROP  P12 P12_c01.jpg scan_box=650,395,880,550 size=700x472
2026-12-02 08:44:08 UTC  CROP  P13 P13_c01.jpg scan_box=1382,362,1595,455 size=700x306
2026-12-02 08:44:08 UTC  CROP  P15 P15_c01.jpg scan_box=502,648,987,753 size=700x152
2026-12-02 08:44:08 UTC  CROP  P15 P15_c02.jpg scan_box=569,732,1164,814 size=700x96
2026-12-02 08:44:08 UTC  CROP  P16 P16_c01.jpg scan_box=656,896,1131,988 size=700x136
2026-12-02 08:44:09 UTC  CROP  P16 P16_c02.jpg scan_box=693,974,1288,1047 size=700x86
2026-12-02 08:44:09 UTC  CROP  P17 P17_c01.jpg scan_box=1226,1064,1549,1128 size=700x139
2026-12-02 08:44:09 UTC  CROP  P19 P19_c01.jpg scan_box=435,1152,612,1216 size=700x253
2026-12-02 08:44:09 UTC  CROP  P20 P20_c01.jpg scan_box=867,1142,1214,1217 size=700x151
2026-12-02 08:44:09 UTC  CROP  P21 P21_c01.jpg scan_box=505,1420,1096,1559 size=700x165
2026-12-02 08:44:10 UTC  CROP  P21 P21_c02.jpg scan_box=590,1688,1149,1835 size=700x184
2026-12-02 08:44:10 UTC  CROP  P22 P22_c01.jpg scan_box=727,1878,1159,1931 size=700x86
2026-12-02 08:44:10 UTC  CROP  P23 P23_c01.jpg scan_box=654,1937,1051,2236 size=700x527
2026-12-02 08:44:10 UTC  CROP  P27 P27_c01.jpg scan_box=479,2281,892,2341 size=700x102
2026-12-02 08:45:14 UTC  CROP  P16 P16_c03.jpg scan_box=1160,949,1285,1016 size=700x375
2026-12-02 08:45:14 UTC  CROP  P27 P27_c02.jpg scan_box=728,2279,884,2332 size=700x238
2026-12-02 08:46:00 UTC  READINGS  places=20 letters=39 seen_sha256=0348b196ebb38632ed5ef79f0d01d3427752d5d90043d45c442cf31be581b0d5
2026-12-02 08:48:03 UTC  CROP  P27 P27_c03.jpg scan_box=1101,2282,1513,2340 size=700x99
2026-12-02 08:48:03 UTC  CROP  X01 X01_c01.jpg scan_box=240,834,525,901 size=700x165 on=G04
2026-12-02 08:48:04 UTC  CROP  X02 X02_c01.jpg scan_box=872,2282,1115,2342 size=700x173 on=G06
2026-12-02 08:50:06 UTC  APPLY  places=20 changed=13 page_sha256=5badb48db9026f03a13984062344b1e98b35b59c8a5ad10c5245128b93a4a2ab answers_sha256=241df9b948cb0146a734de3f90e5b61a11b198d151e2c1f64da13a7433b8db06 unknown_commands=0
2026-12-02 08:50:06 UTC  DONE  all conditions hold
2026-12-02 09:03:14 UTC  DONE  all conditions hold
```
