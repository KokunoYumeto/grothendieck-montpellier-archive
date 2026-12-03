# How the run worked: Q64_14_64_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_14_64_019

Page: cote 64, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:57 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=14
2026-12-03 15:29:31 UTC  CROP  P01 P01_c01.jpg scan_box=690,99,932,160 size=700x176
2026-12-03 15:29:31 UTC  CROP  P02 P02_c01.jpg scan_box=1369,85,1636,144 size=700x155
2026-12-03 15:29:32 UTC  CROP  P06 P06_c01.jpg scan_box=593,427,1187,512 size=700x100
2026-12-03 15:29:32 UTC  CROP  P07 P07_c01.jpg scan_box=704,532,948,657 size=700x359
2026-12-03 15:29:32 UTC  CROP  P08 P08_c01.jpg scan_box=391,855,896,942 size=700x121
2026-12-03 15:29:32 UTC  CROP  P09 P09_c01.jpg scan_box=348,1071,466,1129 size=700x344
2026-12-03 15:29:33 UTC  CROP  P11 P11_c01.jpg scan_box=674,1423,870,1507 size=700x300
2026-12-03 15:29:33 UTC  CROP  P12 P12_c01.jpg scan_box=1148,1375,1320,1471 size=700x391
2026-12-03 15:29:33 UTC  CROP  P13 P13_c01.jpg scan_box=484,1602,897,1756 size=700x261
2026-12-03 15:29:33 UTC  CROP  P13 P13_c02.jpg scan_box=969,1601,1210,1715 size=700x331
2026-12-03 15:29:33 UTC  CROP  P14 P14_c01.jpg scan_box=493,1909,793,2102 size=700x450
2026-12-03 15:29:34 UTC  CROP  P14 P14_c02.jpg scan_box=931,1866,1292,2048 size=700x353
2026-12-03 15:30:15 UTC  READINGS  places=10 letters=20 seen_sha256=52e66e530790dec0d274a37278a4434f72b9c4e1c088c43d6e476bd6312304b3
2026-12-03 15:31:02 UTC  CROP  P13 P13_c03.jpg scan_box=226,1862,504,1954 size=700x232
2026-12-03 15:31:49 UTC  READINGS  places=10 letters=20 seen_sha256=8af9d83633af1698f2bcbb5c22839d6add580d4bce8c6b9e3b1aef36befefa30
2026-12-03 15:31:50 UTC  APPLY  places=10 changed=4 page_sha256=0b7324b907772931d6b58baa44eb0cb02ce21cc22114492a614aae84fb52b1b4 answers_sha256=57fded5554b83be26b46b790e715db732b40edb7cd3f9dcef3da846fefd39678 unknown_commands=0
2026-12-03 15:31:50 UTC  DONE  all conditions hold
```
