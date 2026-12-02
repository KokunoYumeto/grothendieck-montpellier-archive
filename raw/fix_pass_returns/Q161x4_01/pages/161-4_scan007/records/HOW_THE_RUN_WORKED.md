# How the run worked: Q161x4_01_161-4_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_01_161-4_007

Page: cote 161-4, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 08:47:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:36:35 UTC  PLACES  places=21 pictures=3 his=0 placed_by_map=30
2026-12-02 08:37:41 UTC  CROP  P02 P02_c01.jpg scan_box=378,259,455,334 size=700x682
2026-12-02 08:37:41 UTC  CROP  P03 P03_c01.jpg scan_box=1553,270,1625,336 size=700x642
2026-12-02 08:37:41 UTC  CROP  P06 P06_c01.jpg scan_box=162,607,385,854 size=632x700
2026-12-02 08:37:42 UTC  CROP  P08 P08_c01.jpg scan_box=982,614,1194,711 size=700x320
2026-12-02 08:37:42 UTC  CROP  P09 P09_c01.jpg scan_box=1141,645,1309,713 size=700x283
2026-12-02 08:37:42 UTC  CROP  P10 P10_c01.jpg scan_box=1136,730,1247,793 size=700x397
2026-12-02 08:37:42 UTC  CROP  P12 P12_c01.jpg scan_box=1351,724,1509,782 size=700x257
2026-12-02 08:37:42 UTC  CROP  P15 P15_c01.jpg scan_box=1121,850,1364,906 size=700x161
2026-12-02 08:37:43 UTC  CROP  P16 P16_c01.jpg scan_box=1001,855,1074,913 size=700x556
2026-12-02 08:37:43 UTC  CROP  P17 P17_c01.jpg scan_box=1065,897,1342,953 size=700x142
2026-12-02 08:37:43 UTC  CROP  P18 P18_c01.jpg scan_box=1126,931,1563,982 size=700x82
2026-12-02 08:37:43 UTC  CROP  P19 P19_c01.jpg scan_box=656,979,893,1047 size=700x201 on=G03
2026-12-02 08:37:44 UTC  CROP  P20 P20_c01.jpg scan_box=818,979,1030,1049 size=700x231
2026-12-02 08:37:44 UTC  CROP  P21 P21_c01.jpg scan_box=611,1023,1005,1125 size=700x181
2026-12-02 08:37:44 UTC  CROP  P22 P22_c01.jpg scan_box=1021,1057,1116,1120 size=700x464
2026-12-02 08:37:44 UTC  CROP  P23 P23_c01.jpg scan_box=253,1113,520,1187 size=700x194
2026-12-02 08:37:44 UTC  CROP  P24 P24_c01.jpg scan_box=557,1113,949,1194 size=700x145
2026-12-02 08:37:44 UTC  CROP  P25 P25_c01.jpg scan_box=941,1111,1069,1183 size=700x394
2026-12-02 08:37:45 UTC  CROP  P28 P28_c01.jpg scan_box=1276,1303,1696,1381 size=700x130
2026-12-02 08:37:45 UTC  CROP  P29 P29_c01.jpg scan_box=487,1350,661,1435 size=700x342
2026-12-02 08:37:45 UTC  CROP  P30 P30_c01.jpg scan_box=208,1506,1185,1604 size=700x70
2026-12-02 08:38:47 UTC  READINGS  places=21 letters=41 seen_sha256=82af8a253f50d9daba87f5678ee68a739494dc972dce0f195e3b2da1c6b4b098
2026-12-02 08:39:33 UTC  CROP  X01 X01_c01.jpg scan_box=656,412,978,480 size=700x148 on=page.jpg
2026-12-02 08:39:33 UTC  CROP  X02 X02_c01.jpg scan_box=958,972,1245,1052 size=700x195 on=G02
2026-12-02 08:39:33 UTC  CROP  P12 P12_c02.jpg scan_box=1349,734,1537,787 size=700x197 on=G02
2026-12-02 08:42:16 UTC  APPLY  places=21 changed=10 page_sha256=de80662d39658115c5e45737c95a40236a82cd99217f63a94b6d25af86bb5a67 answers_sha256=bc632aafd0340378f46d3523a2adb076db9dd2a579542e3ea90a94f3ee76518b unknown_commands=0
2026-12-02 08:42:16 UTC  DONE  all conditions hold
2026-12-02 08:47:26 UTC  DONE  all conditions hold
```
