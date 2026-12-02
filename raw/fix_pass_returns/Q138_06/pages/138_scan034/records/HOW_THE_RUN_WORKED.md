# How the run worked: Q138_06_138_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_06_138_034

Page: cote 138, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:26 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=22
2026-12-02 11:53:41 UTC  CROP  P01 P01_c01.jpg scan_box=1230,124,1374,279 size=650x700
2026-12-02 11:53:41 UTC  CROP  P01 P01_c02.jpg scan_box=1023,279,1283,353 size=700x199
2026-12-02 11:53:42 UTC  CROP  P02 P02_c01.jpg scan_box=438,402,599,467 size=700x283
2026-12-02 11:53:42 UTC  CROP  P03 P03_c01.jpg scan_box=472,541,929,638 size=700x149
2026-12-02 11:53:42 UTC  CROP  P03 P03_c02.jpg scan_box=931,528,1397,695 size=700x251
2026-12-02 11:53:42 UTC  CROP  P06 P06_c01.jpg scan_box=299,837,462,920 size=700x356
2026-12-02 11:53:42 UTC  CROP  P09 P09_c01.jpg scan_box=314,1035,797,1152 size=700x170
2026-12-02 11:53:43 UTC  CROP  P10 P10_c01.jpg scan_box=1310,1018,1572,1112 size=700x251
2026-12-02 11:53:43 UTC  CROP  P14 P14_c01.jpg scan_box=850,1344,925,1426 size=640x700
2026-12-02 11:53:43 UTC  CROP  P15 P15_c01.jpg scan_box=923,1343,1071,1440 size=700x459
2026-12-02 11:53:43 UTC  CROP  P16 P16_c01.jpg scan_box=1374,1334,1598,1431 size=700x303
2026-12-02 11:53:43 UTC  CROP  P17 P17_c01.jpg scan_box=327,1475,639,1581 size=700x238
2026-12-02 11:53:43 UTC  CROP  P18 P18_c01.jpg scan_box=1098,1455,1232,1570 size=700x601
2026-12-02 11:53:44 UTC  CROP  P19 P19_c01.jpg scan_box=1210,1429,1486,1564 size=700x342
2026-12-02 11:53:44 UTC  CROP  P22 P22_c01.jpg scan_box=1303,1703,1505,1779 size=700x263
2026-12-02 11:53:44 UTC  CROP  X01 X01_c01.jpg scan_box=299,725,384,799 size=700x609 on=G02
2026-12-02 11:53:44 UTC  CROP  X02 X02_c01.jpg scan_box=1365,693,1452,766 size=700x587 on=G02
2026-12-02 11:53:44 UTC  CROP  X03 X03_c01.jpg scan_box=1079,809,1325,884 size=700x213 on=G02
2026-12-02 11:53:44 UTC  CROP  X04 X04_c01.jpg scan_box=1134,932,1231,999 size=700x484 on=G02
2026-12-02 11:53:45 UTC  CROP  X05 X05_c01.jpg scan_box=1418,1140,1629,1215 size=700x249 on=G03
2026-12-02 11:53:45 UTC  CROP  X06 X06_c01.jpg scan_box=677,1367,762,1444 size=700x634 on=G03
2026-12-02 11:53:45 UTC  CROP  X07 X07_c01.jpg scan_box=305,1629,381,1713 size=633x700 on=G03
2026-12-02 11:53:45 UTC  CROP  X08 X08_c01.jpg scan_box=1409,1219,1653,1332 size=700x324 on=G03
2026-12-02 11:54:56 UTC  READINGS  places=13 letters=23 seen_sha256=54ba0ea9f0125eb1be5c2895cd4ba4bbbbca232345a82fdfb8880d8a0ae017d2
2026-12-02 11:57:34 UTC  APPLY  places=13 changed=18 page_sha256=d8132dad1a1a544ea3876f5116cf8b69a5447a320889c22e8fbda55f667be452 answers_sha256=6ea96acc3be91a5568ddecdcea197987d21c4f494c9db5f587bfb4a9eaa809b7 unknown_commands=0
2026-12-02 11:57:34 UTC  DONE  all conditions hold
2026-12-02 12:11:53 UTC  DONE  all conditions hold
```
