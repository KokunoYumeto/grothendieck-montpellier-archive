# How the run worked: Q93_05_93_159

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_05_93_159

Page: cote 93, scan 159. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:28 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=25
2026-12-02 11:38:05 UTC  CROP  P01 P01_c01.jpg scan_box=658,72,879,169 size=700x307
2026-12-02 11:38:06 UTC  CROP  P03 P03_c01.jpg scan_box=605,276,827,362 size=700x271
2026-12-02 11:38:06 UTC  CROP  P04 P04_c01.jpg scan_box=884,463,1138,532 size=700x190
2026-12-02 11:38:06 UTC  CROP  P05 P05_c01.jpg scan_box=922,534,1113,636 size=700x374
2026-12-02 11:38:06 UTC  CROP  P05 P05_c02.jpg scan_box=1176,539,1480,629 size=700x207
2026-12-02 11:38:06 UTC  CROP  P06 P06_c01.jpg scan_box=963,668,1101,752 size=700x426
2026-12-02 11:38:06 UTC  CROP  P07 P07_c01.jpg scan_box=675,785,1017,854 size=700x141
2026-12-02 11:38:07 UTC  CROP  P08 P08_c01.jpg scan_box=1000,725,1135,828 size=700x534
2026-12-02 11:38:07 UTC  CROP  P09 P09_c01.jpg scan_box=1136,722,1397,828 size=700x284
2026-12-02 11:38:07 UTC  CROP  P10 P10_c01.jpg scan_box=286,1010,913,1089 size=700x88
2026-12-02 11:38:07 UTC  CROP  P11 P11_c01.jpg scan_box=406,1069,579,1132 size=700x255
2026-12-02 11:38:07 UTC  CROP  P13 P13_c01.jpg scan_box=1267,987,1669,1097 size=700x192
2026-12-02 11:38:08 UTC  CROP  P14 P14_c01.jpg scan_box=758,1114,1072,1182 size=700x152
2026-12-02 11:38:08 UTC  CROP  P15 P15_c01.jpg scan_box=306,1163,1032,1230 size=700x65 on=G03
2026-12-02 11:38:08 UTC  CROP  P17 P17_c01.jpg scan_box=679,1244,820,1290 size=700x228
2026-12-02 11:38:08 UTC  CROP  P19 P19_c01.jpg scan_box=532,1343,685,1418 size=700x343
2026-12-02 11:38:09 UTC  CROP  P20 P20_c01.jpg scan_box=297,1453,583,1513 size=700x147
2026-12-02 11:38:09 UTC  CROP  P21 P21_c01.jpg scan_box=556,1498,897,1593 size=700x195
2026-12-02 11:38:09 UTC  CROP  P22 P22_c01.jpg scan_box=1023,1564,1361,1662 size=700x203
2026-12-02 11:38:09 UTC  CROP  P25 P25_c01.jpg scan_box=582,1905,811,1990 size=700x260
2026-12-02 11:39:14 UTC  READINGS  places=19 letters=37 seen_sha256=fb94e6bc498f764cb7c809284d8a55c9ea397e07eb7dfe72aa52921ee0e8fe5a
2026-12-02 11:40:16 UTC  CROP  P09 P09_c02.jpg scan_box=1457,753,1614,825 size=700x321
2026-12-02 11:40:16 UTC  CROP  P21 P21_c02.jpg scan_box=950,1500,1083,1584 size=700x442
2026-12-02 11:40:16 UTC  CROP  P11 P11_c02.jpg scan_box=307,479,507,561 size=700x287 on=G01
2026-12-02 11:40:16 UTC  CROP  P01 P01_c02.jpg scan_box=975,73,1053,167 size=581x700
2026-12-02 11:42:38 UTC  APPLY  places=19 changed=9 page_sha256=9987ec46d6d40c63fab67ac0d9834c659d9b61692f1079fc6174a7df8ae94ff8 answers_sha256=368d9ae3fcb1bf5c4d63e1fe73ac487b4e1b3178424204472af6be33151b8904 unknown_commands=0
2026-12-02 11:42:38 UTC  DONE  all conditions hold
2026-12-02 12:15:42 UTC  DONE  all conditions hold
2026-12-02 12:20:56 UTC  DONE  all conditions hold
```
