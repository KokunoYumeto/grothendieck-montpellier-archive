# How the run worked: Q55_04_55_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_04_55_018

Page: cote 55, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:43 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=24
2026-12-02 11:48:30 UTC  CROP  P02 P02_c01.jpg scan_box=1593,108,1733,181 size=700x365
2026-12-02 11:48:30 UTC  CROP  P03 P03_c01.jpg scan_box=1310,173,1693,243 size=700x128
2026-12-02 11:48:30 UTC  CROP  P03 P03_c02.jpg scan_box=1232,231,1708,321 size=700x132
2026-12-02 11:48:31 UTC  CROP  P04 P04_c01.jpg scan_box=314,314,661,383 size=700x139
2026-12-02 11:48:31 UTC  CROP  P05 P05_c01.jpg scan_box=1330,374,1729,553 size=700x314
2026-12-02 11:48:31 UTC  CROP  P06 P06_c01.jpg scan_box=535,445,632,623 size=381x700
2026-12-02 11:48:31 UTC  CROP  P07 P07_c01.jpg scan_box=639,636,858,710 size=700x237
2026-12-02 11:48:31 UTC  CROP  P10 P10_c01.jpg scan_box=339,1236,574,1311 size=700x223
2026-12-02 11:48:31 UTC  CROP  P13 P13_c01.jpg scan_box=352,1412,687,1518 size=700x221
2026-12-02 11:48:32 UTC  CROP  P14 P14_c01.jpg scan_box=358,1550,725,1631 size=700x154
2026-12-02 11:48:32 UTC  CROP  P15 P15_c01.jpg scan_box=1324,1544,1524,1632 size=700x308
2026-12-02 11:48:32 UTC  CROP  P16 P16_c01.jpg scan_box=1542,1559,1725,1638 size=700x302
2026-12-02 11:48:32 UTC  CROP  P20 P20_c01.jpg scan_box=1178,2021,1298,2085 size=700x373
2026-12-02 11:48:32 UTC  CROP  P21 P21_c01.jpg scan_box=878,2059,1231,2155 size=700x190
2026-12-02 11:48:32 UTC  CROP  P22 P22_c01.jpg scan_box=1492,2091,1656,2171 size=700x341
2026-12-02 11:48:33 UTC  CROP  P23 P23_c01.jpg scan_box=786,2160,870,2198 size=700x317
2026-12-02 11:54:36 UTC  CROP  P24 P24_c01.jpg scan_box=962,2154,1043,2204 size=700x432
2026-12-02 11:55:41 UTC  READINGS  places=15 letters=27 seen_sha256=33f5a742f366413d55f638d34071b7a31ce7803dd26d4acf25f5af47e0a71e3c
2026-12-02 12:01:23 UTC  CROP  P13 P13_c02.jpg scan_box=1304,1337,1658,1411 size=700x146
2026-12-02 12:06:05 UTC  CROP  X01 X01_c01.jpg scan_box=630,1332,940,1418 size=700x194 on=G04
2026-12-02 12:09:07 UTC  APPLY  places=15 changed=11 page_sha256=ce4679c56339bc8646705ea7f66ec73476ecbd1c6e3d172554cce3bcf48f0506 answers_sha256=aa0703ed48d0f386648a9f522fa60fb96c5e4b1aa6a8e30f91802fae9ae04961 unknown_commands=0
2026-12-02 12:09:07 UTC  DONE  all conditions hold
2026-12-02 12:10:24 UTC  APPLY  places=15 changed=11 page_sha256=ce4679c56339bc8646705ea7f66ec73476ecbd1c6e3d172554cce3bcf48f0506 answers_sha256=aa0703ed48d0f386648a9f522fa60fb96c5e4b1aa6a8e30f91802fae9ae04961 unknown_commands=0
2026-12-02 12:10:24 UTC  DONE  all conditions hold
2026-12-02 12:11:35 UTC  DONE  all conditions hold
```
