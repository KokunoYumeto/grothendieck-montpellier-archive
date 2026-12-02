# How the run worked: Q85_07_85_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_07_85_036

Page: cote 85, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 10:03:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:27:04 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=34
2026-12-02 09:28:59 UTC  CROP  P03 P03_c01.jpg scan_box=955,32,1245,87 size=700x133
2026-12-02 09:28:59 UTC  CROP  P04 P04_c01.jpg scan_box=1014,59,1585,127 size=700x83
2026-12-02 09:28:59 UTC  CROP  P05 P05_c01.jpg scan_box=1130,104,1344,156 size=700x170
2026-12-02 09:28:59 UTC  CROP  P06 P06_c01.jpg scan_box=1153,117,1656,225 size=700x150
2026-12-02 09:28:59 UTC  CROP  P07 P07_c01.jpg scan_box=683,169,1055,263 size=700x177
2026-12-02 09:28:59 UTC  CROP  P07 P07_c02.jpg scan_box=1143,357,1581,468 size=700x177
2026-12-02 09:29:00 UTC  CROP  P09 P09_c01.jpg scan_box=586,588,870,662 size=700x182
2026-12-02 09:29:00 UTC  CROP  P10 P10_c01.jpg scan_box=1486,584,1592,667 size=700x548
2026-12-02 09:29:00 UTC  CROP  P12 P12_c01.jpg scan_box=732,671,1358,798 size=700x142 on=G02
2026-12-02 09:29:00 UTC  CROP  P13 P13_c01.jpg scan_box=187,682,541,867 size=700x366 on=M01
2026-12-02 09:29:00 UTC  CROP  P14 P14_c01.jpg scan_box=1339,896,1661,971 size=700x163
2026-12-02 09:29:00 UTC  CROP  P15 P15_c01.jpg scan_box=1039,937,1463,991 size=700x89
2026-12-02 09:29:00 UTC  CROP  P16 P16_c01.jpg scan_box=1278,1025,1351,1070 size=700x432
2026-12-02 09:29:01 UTC  CROP  P17 P17_c01.jpg scan_box=1355,1072,1437,1134 size=700x529
2026-12-02 09:29:01 UTC  CROP  P18 P18_c01.jpg scan_box=1445,1073,1617,1138 size=700x265
2026-12-02 09:29:01 UTC  CROP  P20 P20_c01.jpg scan_box=875,988,999,1070 size=700x463
2026-12-02 09:29:01 UTC  CROP  P21 P21_c01.jpg scan_box=782,1291,1167,1383 size=700x167
2026-12-02 09:29:01 UTC  CROP  P22 P22_c01.jpg scan_box=471,1416,608,1504 size=700x450
2026-12-02 09:29:01 UTC  CROP  P23 P23_c01.jpg scan_box=888,1418,1159,1504 size=700x222
2026-12-02 09:29:02 UTC  CROP  P27 P27_c01.jpg scan_box=720,1694,993,1754 size=700x154
2026-12-02 09:29:02 UTC  CROP  P28 P28_c01.jpg scan_box=884,1769,1062,1832 size=700x248
2026-12-02 09:29:02 UTC  CROP  P35 P35_c01.jpg scan_box=63,21,267,121 size=700x343 on=G01
2026-12-02 09:29:02 UTC  CROP  P37 P37_c01.jpg scan_box=112,788,738,1003 size=700x240
2026-12-02 09:29:02 UTC  CROP  P38 P38_c01.jpg scan_box=19,960,328,1366 size=533x700
2026-12-02 09:30:18 UTC  CROP  P09 P09_c02.jpg scan_box=889,568,1308,671 size=700x172
2026-12-02 09:30:18 UTC  CROP  P12 P12_c02.jpg scan_box=1024,675,1628,757 size=700x95 on=G02
2026-12-02 09:31:20 UTC  READINGS  places=23 letters=45 seen_sha256=3100871b1120ae00f3b00003c6e20aec65e120a58a5ac75d5c0a25ae4b29287a
2026-12-02 09:33:13 UTC  CROP  P13 P13_c02.jpg scan_box=1024,675,1616,759 size=700x99 on=G02
2026-12-02 09:33:13 UTC  CROP  X01 X01_c01.jpg scan_box=794,1597,884,1656 size=700x459 on=G04
2026-12-02 09:34:13 UTC  CROP  X02 X02_c01.jpg scan_box=1051,940,1335,998 size=700x143 on=G03
2026-12-02 09:39:00 UTC  APPLY  places=23 changed=13 page_sha256=fd907903ca3f49f3b42745107a6a516b75e6f23e3b0a96abdce1534648ec71fb answers_sha256=0197db7f692cc8add6d3534403f0221468084f1caa7c7cf5a899eabee5eae95c unknown_commands=0
2026-12-02 09:39:00 UTC  DONE  all conditions hold
2026-12-02 10:03:18 UTC  DONE  all conditions hold
```
