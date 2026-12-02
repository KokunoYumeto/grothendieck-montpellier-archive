# How the run worked: Q19_01_19_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_01_19_007

Page: cote 19, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 10:05:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 21 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:54:10 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=33
2026-12-02 09:55:41 UTC  CROP  P02 P02_c01.jpg scan_box=1297,124,1471,228 size=700x418
2026-12-02 09:55:41 UTC  CROP  P04 P04_c01.jpg scan_box=779,193,1496,274 size=700x79
2026-12-02 09:55:42 UTC  CROP  P06 P06_c01.jpg scan_box=270,343,778,427 size=700x116
2026-12-02 09:55:42 UTC  CROP  P07 P07_c01.jpg scan_box=270,432,484,508 size=700x249
2026-12-02 09:55:42 UTC  CROP  P08 P08_c01.jpg scan_box=956,460,1624,528 size=700x71
2026-12-02 09:55:42 UTC  CROP  P09 P09_c01.jpg scan_box=306,519,510,582 size=700x216
2026-12-02 09:55:42 UTC  CROP  P10 P10_c01.jpg scan_box=974,498,1049,543 size=700x420
2026-12-02 09:55:42 UTC  CROP  P11 P11_c01.jpg scan_box=1058,492,1508,557 size=700x101
2026-12-02 09:55:43 UTC  CROP  P12 P12_c01.jpg scan_box=1493,473,1636,540 size=700x328
2026-12-02 09:55:43 UTC  CROP  P13 P13_c01.jpg scan_box=273,720,892,808 size=700x100
2026-12-02 09:55:43 UTC  CROP  P14 P14_c01.jpg scan_box=258,830,449,886 size=700x205
2026-12-02 09:55:43 UTC  CROP  P15 P15_c01.jpg scan_box=463,804,1193,899 size=700x91
2026-12-02 09:55:43 UTC  CROP  P16 P16_c01.jpg scan_box=784,865,900,940 size=700x453
2026-12-02 09:55:43 UTC  CROP  P17 P17_c01.jpg scan_box=284,935,562,1031 size=700x242
2026-12-02 09:55:44 UTC  CROP  P18 P18_c01.jpg scan_box=1206,996,1543,1068 size=700x150
2026-12-02 09:55:44 UTC  CROP  P20 P20_c01.jpg scan_box=1074,1067,1558,1201 size=700x194
2026-12-02 09:55:44 UTC  CROP  P21 P21_c01.jpg scan_box=472,1202,717,1291 size=700x254
2026-12-02 09:55:44 UTC  CROP  P22 P22_c01.jpg scan_box=462,1301,580,1393 size=700x546
2026-12-02 09:55:44 UTC  CROP  P23 P23_c01.jpg scan_box=737,1287,883,1355 size=700x326
2026-12-02 09:55:44 UTC  CROP  P24 P24_c01.jpg scan_box=825,1392,1407,1491 size=700x119
2026-12-02 09:55:45 UTC  CROP  P25 P25_c01.jpg scan_box=378,1595,498,1679 size=700x490
2026-12-02 09:55:45 UTC  CROP  P27 P27_c01.jpg scan_box=1472,1576,1623,1636 size=700x278
2026-12-02 09:55:45 UTC  CROP  P28 P28_c01.jpg scan_box=316,1680,503,1761 size=700x303
2026-12-02 09:55:45 UTC  CROP  P29 P29_c01.jpg scan_box=894,1623,1477,1723 size=700x120
2026-12-02 09:55:45 UTC  CROP  P32 P32_c01.jpg scan_box=888,1733,1217,1820 size=700x185
2026-12-02 09:55:45 UTC  CROP  P33 P33_c01.jpg scan_box=316,1904,598,1997 size=700x231
2026-12-02 09:55:46 UTC  CROP  P34 P34_c01.jpg scan_box=11,484,296,984 size=399x700 on=page.jpg
2026-12-02 09:57:26 UTC  READINGS  places=28 letters=55 seen_sha256=17293ccad37a00d251d59b54fd5dfcd6f4a3a5c36306cb0e3f4d231840ed945e
2026-12-02 10:00:04 UTC  CROP  X01 X01_c01.jpg scan_box=258,541,656,637 size=700x169 on=G01
2026-12-02 10:00:04 UTC  CROP  X02 X02_c01.jpg scan_box=440,972,1111,1040 size=700x71 on=G02
2026-12-02 10:00:04 UTC  CROP  P29 P29_c02.jpg scan_box=1376,1607,1638,1703 size=700x256
2026-12-02 10:01:34 UTC  CROP  P06 P06_c02.jpg scan_box=738,336,984,408 size=700x205
2026-12-02 10:01:34 UTC  CROP  P20 P20_c02.jpg scan_box=1330,1088,1434,1158 size=700x471
2026-12-02 10:01:34 UTC  CROP  P15 P15_c02.jpg scan_box=1148,810,1444,874 size=700x151
2026-12-02 10:03:50 UTC  APPLY  places=28 changed=8 page_sha256=64031ede3fbf68f3309347f2a45dde5e49624911c73e9166d57ef61c752810f8 answers_sha256=4e57c55a8f997921813eb5c4b0fb142a1e0bda1cfdf95cbb648ce58459d98acb unknown_commands=0
2026-12-02 10:03:50 UTC  DONE  all conditions hold
2026-12-02 10:04:38 UTC  APPLY  places=28 changed=8 page_sha256=64031ede3fbf68f3309347f2a45dde5e49624911c73e9166d57ef61c752810f8 answers_sha256=84a2a4196cf5d07b981f45d30a969141d4af3a01e3249ede41955d24048b8473 unknown_commands=0
2026-12-02 10:04:38 UTC  DONE  all conditions hold
2026-12-02 10:05:13 UTC  DONE  all conditions hold
```
