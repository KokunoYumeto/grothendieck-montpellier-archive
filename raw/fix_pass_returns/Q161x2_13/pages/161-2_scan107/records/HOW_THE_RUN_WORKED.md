# How the run worked: Q161x2_13_161-2_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_13_161-2_107

Page: cote 161-2, scan 107. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 8 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:55:12 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=30
2026-12-02 08:56:07 UTC  CROP  P01 P01_c01.jpg scan_box=553,55,865,134 size=700x177
2026-12-02 08:56:07 UTC  CROP  P02 P02_c01.jpg scan_box=497,187,711,262 size=700x245
2026-12-02 08:56:08 UTC  CROP  P03 P03_c01.jpg scan_box=680,280,999,353 size=700x160
2026-12-02 08:56:08 UTC  CROP  P03 P03_c02.jpg scan_box=1075,286,1461,370 size=700x152
2026-12-02 08:56:08 UTC  CROP  P04 P04_c01.jpg scan_box=328,347,494,420 size=700x308
2026-12-02 08:56:08 UTC  CROP  P05 P05_c01.jpg scan_box=884,348,1046,407 size=700x255
2026-12-02 08:56:08 UTC  CROP  P06 P06_c01.jpg scan_box=1207,347,1517,415 size=700x154
2026-12-02 08:56:09 UTC  CROP  P07 P07_c01.jpg scan_box=581,485,1017,571 size=700x138
2026-12-02 08:56:09 UTC  CROP  P09 P09_c01.jpg scan_box=832,651,1011,707 size=700x219
2026-12-02 08:56:09 UTC  CROP  P10 P10_c01.jpg scan_box=1013,617,1133,691 size=700x432
2026-12-02 08:56:09 UTC  CROP  P11 P11_c01.jpg scan_box=1141,628,1415,696 size=700x174
2026-12-02 08:56:09 UTC  CROP  P12 P12_c01.jpg scan_box=1219,737,1397,803 size=700x260
2026-12-02 08:56:09 UTC  CROP  P13 P13_c01.jpg scan_box=200,798,690,858 size=700x86
2026-12-02 08:56:09 UTC  CROP  P15 P15_c01.jpg scan_box=388,893,667,965 size=700x181
2026-12-02 08:56:10 UTC  CROP  P16 P16_c01.jpg scan_box=882,886,1025,953 size=700x328
2026-12-02 08:57:20 UTC  CROP  P18 P18_c01.jpg scan_box=1368,894,1677,950 size=700x127
2026-12-02 08:57:20 UTC  CROP  P19 P19_c01.jpg scan_box=623,965,770,1020 size=700x262
2026-12-02 08:57:20 UTC  CROP  P20 P20_c01.jpg scan_box=659,1005,1012,1098 size=700x184
2026-12-02 08:57:20 UTC  CROP  P20 P20_c02.jpg scan_box=1137,999,1547,1086 size=700x149
2026-12-02 08:57:20 UTC  CROP  P22 P22_c01.jpg scan_box=433,1132,593,1193 size=700x267 on=G05
2026-12-02 08:57:20 UTC  CROP  P23 P23_c01.jpg scan_box=809,1164,993,1253 size=700x339
2026-12-02 08:57:20 UTC  CROP  P25 P25_c01.jpg scan_box=1436,1257,1532,1341 size=700x612
2026-12-02 08:57:21 UTC  CROP  P27 P27_c01.jpg scan_box=1052,1334,1204,1405 size=700x327
2026-12-02 08:57:21 UTC  CROP  P29 P29_c01.jpg scan_box=1277,1414,1383,1480 size=700x436
2026-12-02 08:57:21 UTC  CROP  P30 P30_c01.jpg scan_box=638,1463,959,1540 size=700x168
2026-12-02 08:57:21 UTC  CROP  P30 P30_c02.jpg scan_box=1404,1481,1687,1556 size=700x186
2026-12-02 08:58:31 UTC  READINGS  places=24 letters=47 seen_sha256=5fa0cb85ccd37f4c10bccb43b0f1d059d3d64cae744cce67c38dd6e0763a041d
2026-12-02 09:00:16 UTC  CROP  P01 P01_c02.jpg scan_box=198,146,315,209 size=700x377
2026-12-02 09:00:16 UTC  CROP  X01 X01_c01.jpg scan_box=1040,1245,1327,1317 size=700x176 on=G05
2026-12-02 09:00:16 UTC  CROP  P27 P27_c02.jpg scan_box=949,1265,1407,1396 size=700x200
2026-12-02 09:02:09 UTC  APPLY  places=24 changed=9 page_sha256=286356ea5f2d155ba28de14d6a7cc247493a43c58dbe69b2aae51b43498886ce answers_sha256=4adc986e3f1660f12dc1589e5082f090ead2d3958273031549df64a081e648f0 unknown_commands=0
2026-12-02 09:02:10 UTC  DONE  all conditions hold
2026-12-02 09:04:25 UTC  DONE  all conditions hold
```
