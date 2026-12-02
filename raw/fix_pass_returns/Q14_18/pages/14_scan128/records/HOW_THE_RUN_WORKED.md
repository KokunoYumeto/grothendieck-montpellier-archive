# How the run worked: Q14_18_14_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_18_14_128

Page: cote 14, scan 128. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:37 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=13
2026-12-02 11:53:02 UTC  CROP  P01 P01_c01.jpg scan_box=1056,102,1144,164 size=700x493
2026-12-02 11:53:02 UTC  CROP  P02 P02_c01.jpg scan_box=296,306,505,506 size=700x670
2026-12-02 11:53:03 UTC  CROP  P02 P02_c02.jpg scan_box=509,312,683,479 size=700x672
2026-12-02 11:53:03 UTC  CROP  P03 P03_c01.jpg scan_box=459,495,789,582 size=700x185
2026-12-02 11:53:03 UTC  CROP  P04 P04_c01.jpg scan_box=731,537,1181,719 size=700x283
2026-12-02 11:53:03 UTC  CROP  P05 P05_c01.jpg scan_box=229,573,491,798 size=700x601
2026-12-02 11:53:03 UTC  CROP  P06 P06_c01.jpg scan_box=332,868,412,954 size=651x700
2026-12-02 11:53:04 UTC  CROP  P07 P07_c01.jpg scan_box=481,787,824,944 size=700x320
2026-12-02 11:53:04 UTC  CROP  P07 P07_c02.jpg scan_box=521,933,865,1067 size=700x273
2026-12-02 11:53:04 UTC  CROP  P09 P09_c01.jpg scan_box=1007,753,1418,861 size=700x184
2026-12-02 11:54:02 UTC  CROP  P10 P10_c01.jpg scan_box=625,1283,1176,1428 size=700x184
2026-12-02 11:54:03 UTC  CROP  P10 P10_c02.jpg scan_box=1171,1265,1572,1416 size=700x264
2026-12-02 11:54:04 UTC  CROP  P10 P10_c03.jpg scan_box=627,1405,1284,1576 size=700x182
2026-12-02 11:54:04 UTC  CROP  P11 P11_c01.jpg scan_box=310,1285,572,1529 size=700x652
2026-12-02 11:54:04 UTC  CROP  P13 P13_c01.jpg scan_box=1111,1658,1642,1774 size=700x153
2026-12-02 11:54:04 UTC  CROP  P13 P13_c02.jpg scan_box=1130,1765,1457,1877 size=700x240
2026-12-02 11:54:05 UTC  CROP  P14 P14_c01.jpg scan_box=651,1814,794,1887 size=700x357
2026-12-02 11:54:05 UTC  CROP  P15 P15_c01.jpg scan_box=520,1886,761,1959 size=700x212
2026-12-02 11:54:05 UTC  CROP  P16 P16_c01.jpg scan_box=606,335,1018,419 size=700x143 on=page.jpg
2026-12-02 11:54:05 UTC  CROP  P17 P17_c01.jpg scan_box=1010,840,1386,1074 size=700x436 on=G03
2026-12-02 11:54:06 UTC  CROP  P19 P19_c01.jpg scan_box=363,2048,616,2121 size=700x202 on=G05
2026-12-02 11:56:19 UTC  READINGS  places=16 letters=30 seen_sha256=d4b86a60a5824cc8ab4ae6b3243770e0783e9cc79621388c014a496358f4c311
2026-12-02 11:57:20 UTC  CROP  P05 P05_c02.jpg scan_box=1047,659,1356,758 size=700x224
2026-12-02 11:57:20 UTC  CROP  P09 P09_c02.jpg scan_box=339,1314,415,1416 size=522x700 on=G04
2026-12-02 11:57:20 UTC  CROP  P11 P11_c02.jpg scan_box=300,1589,693,1693 size=700x185 on=G05
2026-12-02 11:57:20 UTC  CROP  P16 P16_c02.jpg scan_box=220,590,521,749 size=700x370 on=G02
2026-12-02 12:01:38 UTC  CROP  X01 X01_c01.jpg scan_box=476,1131,833,1219 size=700x173 on=G04
2026-12-02 12:01:38 UTC  CROP  X02 X02_c01.jpg scan_box=307,1682,976,1784 size=700x107 on=G05
2026-12-02 12:03:58 UTC  APPLY  places=16 changed=13 page_sha256=e4b94f5531b1a0a87ffb9901ea502adb8def5413c87efb9852bb35e1d080daa4 answers_sha256=404e1289e4ac4c2a23aff3acc18ce5dc83cc814bc5c9cfc566f1209fc161f89e unknown_commands=0
2026-12-02 12:03:58 UTC  DONE  all conditions hold
2026-12-02 12:16:50 UTC  DONE  all conditions hold
```
