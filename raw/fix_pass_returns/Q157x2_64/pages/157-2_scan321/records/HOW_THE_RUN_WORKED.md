# How the run worked: Q157x2_64_157-2_321

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_64_157-2_321

Page: cote 157-2, scan 321. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:35 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=24
2026-12-03 15:40:10 UTC  CROP  P01 P01_c01.jpg scan_box=655,181,738,251 size=700x590
2026-12-03 15:40:10 UTC  CROP  P02 P02_c01.jpg scan_box=891,167,988,247 size=700x577
2026-12-03 15:40:11 UTC  CROP  P04 P04_c01.jpg scan_box=607,449,832,539 size=700x280
2026-12-03 15:40:11 UTC  CROP  P05 P05_c01.jpg scan_box=1305,515,1609,603 size=700x203
2026-12-03 15:40:12 UTC  CROP  P07 P07_c01.jpg scan_box=1032,954,1149,1038 size=700x503
2026-12-03 15:40:12 UTC  CROP  P11 P11_c01.jpg scan_box=1333,1212,1523,1297 size=700x313
2026-12-03 15:40:12 UTC  CROP  P12 P12_c01.jpg scan_box=494,1446,690,1546 size=700x357
2026-12-03 15:40:12 UTC  CROP  P16 P16_c01.jpg scan_box=1191,1636,1443,1725 size=700x247
2026-12-03 15:40:13 UTC  CROP  P16 P16_c02.jpg scan_box=1375,1625,1566,1720 size=700x348
2026-12-03 15:40:13 UTC  CROP  P21 P21_c01.jpg scan_box=243,2134,469,2195 size=700x189
2026-12-03 15:40:13 UTC  CROP  P22 P22_c01.jpg scan_box=1061,2083,1170,2151 size=700x437
2026-12-03 15:40:13 UTC  CROP  P23 P23_c01.jpg scan_box=367,2178,768,2243 size=700x113
2026-12-03 15:42:02 UTC  CROP  P16 P16_c03.jpg scan_box=1459,1717,1562,1785 size=700x462
2026-12-03 15:42:22 UTC  READINGS  places=11 letters=11 seen_sha256=9a812adb2e9bb322928b77fd7b01cfc6c5b2cb50fa477fefb7f7f827f4773973
2026-12-03 15:44:15 UTC  CROP  X01 X01_c01.jpg scan_box=239,790,364,870 size=700x448 on=G02
2026-12-03 15:44:15 UTC  CROP  X02 X02_c01.jpg scan_box=564,1550,749,1627 size=700x291 on=G03
2026-12-03 15:44:15 UTC  CROP  X03 X03_c01.jpg scan_box=1024,1607,1205,1696 size=700x344 on=G04
2026-12-03 15:44:39 UTC  CROP  P13 P13_c01.jpg scan_box=1441,1485,1566,1596 size=700x622 on=G03
2026-12-03 15:45:32 UTC  APPLY  places=11 changed=11 page_sha256=98ba3990fc96240ac3131272af854c4d499c14b212fc6764124d167633252cdb answers_sha256=3858533a7febe905f097cc0ef42869a8dd4cc91c79e60d2f065290a75a5a0241 unknown_commands=0
2026-12-03 15:45:32 UTC  DONE  all conditions hold
2026-12-03 15:56:31 UTC  DONE  all conditions hold
```
