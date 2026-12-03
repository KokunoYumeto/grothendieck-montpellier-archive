# How the run worked: Q29_27_29_180

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_27_29_180

Page: cote 29, scan 180. Written by tools/done.py from out/progress.log, 2026-12-03 14:18:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:13:42 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=22
2026-12-03 14:14:39 UTC  CROP  P01 P01_c01.jpg scan_box=951,38,1129,107 size=700x271
2026-12-03 14:14:39 UTC  CROP  P03 P03_c01.jpg scan_box=877,289,1105,340 size=700x157
2026-12-03 14:14:39 UTC  CROP  P04 P04_c01.jpg scan_box=590,380,809,450 size=700x224
2026-12-03 14:14:40 UTC  CROP  P05 P05_c01.jpg scan_box=1072,355,1470,427 size=700x127
2026-12-03 14:14:40 UTC  CROP  P06 P06_c01.jpg scan_box=1073,413,1506,541 size=700x207
2026-12-03 14:14:40 UTC  CROP  P09 P09_c01.jpg scan_box=1408,848,1580,910 size=700x252
2026-12-03 14:14:40 UTC  CROP  P11 P11_c01.jpg scan_box=960,1048,1187,1129 size=700x250
2026-12-03 14:14:40 UTC  CROP  P14 P14_c01.jpg scan_box=1275,1216,1379,1290 size=700x498
2026-12-03 14:14:40 UTC  CROP  P15 P15_c01.jpg scan_box=1513,1189,1681,1289 size=700x417
2026-12-03 14:14:41 UTC  CROP  P16 P16_c01.jpg scan_box=957,1325,1083,1412 size=700x483
2026-12-03 14:14:41 UTC  CROP  P19 P19_c01.jpg scan_box=956,1421,1105,1486 size=700x305
2026-12-03 14:14:41 UTC  CROP  P20 P20_c01.jpg scan_box=1242,1403,1412,1474 size=700x292
2026-12-03 14:14:41 UTC  CROP  P21 P21_c01.jpg scan_box=837,1493,1306,1583 size=700x134
2026-12-03 14:14:41 UTC  CROP  P22 P22_c01.jpg scan_box=1330,1480,1593,1561 size=700x216
2026-12-03 14:14:41 UTC  CROP  P23 P23_c01.jpg scan_box=76,1192,316,1378 size=700x542
2026-12-03 14:14:41 UTC  CROP  P23 P23_c02.jpg scan_box=69,1281,371,1576 size=700x684
2026-12-03 14:15:30 UTC  READINGS  places=15 letters=29 seen_sha256=1ffeb008397eb1be61a96de5b79aadf9d29722d436a5f020bac4e51e6412149a
2026-12-03 14:16:58 UTC  CROP  P06 P06_c02.jpg scan_box=1071,419,1272,483 size=700x223
2026-12-03 14:16:58 UTC  CROP  X01 X01_c01.jpg scan_box=728,884,817,937 size=700x417 on=G02
2026-12-03 14:16:58 UTC  CROP  X02 X02_c01.jpg scan_box=940,981,1021,1038 size=700x493 on=G02
2026-12-03 14:18:17 UTC  APPLY  places=15 changed=8 page_sha256=33c912abc1e2cd5a08b3309d56dc5005f240c4a7bde5d8865848a040fdc78647 answers_sha256=725d7ace821d8555b9639722e0f409c366d89d508107117a237265300928bb9e unknown_commands=0
2026-12-03 14:18:17 UTC  DONE  all conditions hold
```
