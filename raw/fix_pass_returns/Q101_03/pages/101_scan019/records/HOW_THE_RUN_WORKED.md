# How the run worked: Q101_03_101_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_03_101_019

Page: cote 101, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:46 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=27
2026-12-02 11:46:54 UTC  CROP  P01 P01_c01.jpg scan_box=773,181,1155,298 size=700x214
2026-12-02 11:46:54 UTC  CROP  P03 P03_c01.jpg scan_box=770,477,1149,558 size=700x150
2026-12-02 11:46:54 UTC  CROP  P04 P04_c01.jpg scan_box=1434,486,1696,574 size=700x235
2026-12-02 11:46:55 UTC  CROP  P05 P05_c01.jpg scan_box=280,644,778,724 size=700x112
2026-12-02 11:46:55 UTC  CROP  P06 P06_c01.jpg scan_box=439,783,872,865 size=700x133
2026-12-02 11:46:55 UTC  CROP  P06 P06_c02.jpg scan_box=854,773,1136,881 size=700x268
2026-12-02 11:46:55 UTC  CROP  P07 P07_c01.jpg scan_box=1461,960,1632,1035 size=700x307
2026-12-02 11:46:55 UTC  CROP  P08 P08_c01.jpg scan_box=1147,1024,1377,1120 size=700x292
2026-12-02 11:46:56 UTC  CROP  P09 P09_c01.jpg scan_box=1410,1004,1709,1126 size=700x286
2026-12-02 11:46:56 UTC  CROP  P10 P10_c01.jpg scan_box=599,1126,776,1191 size=700x257
2026-12-02 11:46:56 UTC  CROP  P12 P12_c01.jpg scan_box=741,1180,990,1276 size=700x270
2026-12-02 11:46:56 UTC  CROP  P14 P14_c01.jpg scan_box=333,1306,447,1393 size=700x534
2026-12-02 11:46:57 UTC  CROP  P16 P16_c01.jpg scan_box=330,1418,405,1481 size=700x588
2026-12-02 11:46:57 UTC  CROP  P17 P17_c01.jpg scan_box=594,1368,1089,1458 size=700x127
2026-12-02 11:46:57 UTC  CROP  P18 P18_c01.jpg scan_box=806,1517,1166,1605 size=700x171
2026-12-02 11:46:57 UTC  CROP  P19 P19_c01.jpg scan_box=309,1571,1207,1664 size=700x72
2026-12-02 11:46:57 UTC  CROP  P20 P20_c01.jpg scan_box=871,1650,995,1744 size=700x531
2026-12-02 11:46:57 UTC  CROP  P21 P21_c01.jpg scan_box=1148,1647,1402,1733 size=700x237
2026-12-02 11:46:58 UTC  CROP  P22 P22_c01.jpg scan_box=633,1748,950,1845 size=700x214
2026-12-02 11:46:58 UTC  CROP  P23 P23_c01.jpg scan_box=1091,1752,1595,1841 size=700x124
2026-12-02 11:46:58 UTC  CROP  P24 P24_c01.jpg scan_box=633,1862,1036,1941 size=700x137
2026-12-02 11:46:58 UTC  CROP  P24 P24_c02.jpg scan_box=1103,1859,1437,1947 size=700x184
2026-12-02 11:46:58 UTC  CROP  P25 P25_c01.jpg scan_box=1098,1978,1555,2066 size=700x135
2026-12-02 11:46:58 UTC  CROP  P26 P26_c01.jpg scan_box=528,2082,1170,2151 size=700x75
2026-12-02 11:46:59 UTC  CROP  P27 P27_c01.jpg scan_box=1211,2078,1320,2148 size=700x450
2026-12-02 11:46:59 UTC  CROP  P28 P28_c01.jpg scan_box=16,569,340,1101 size=426x700 on=G02
2026-12-02 11:46:59 UTC  CROP  P29 P29_c01.jpg scan_box=1311,1376,1705,1528 size=700x270 on=G04
2026-12-02 11:50:10 UTC  READINGS  places=25 letters=49 seen_sha256=b593552fde9aa99cc027ec9a8886f5ef00fcc51821ef2b6ce6fae8294ce9219e
2026-12-02 11:52:48 UTC  CROP  P28 P28_c02.jpg scan_box=11,23,248,149 size=700x372
2026-12-02 11:52:48 UTC  CROP  P29 P29_c02.jpg scan_box=14,521,422,1100 size=493x700 on=G02
2026-12-02 11:56:24 UTC  APPLY  places=25 changed=13 page_sha256=89a0e772893b951d4df1486b49e848d772d653881ed9c5147e81e641970de317 answers_sha256=592ba46b642282288c36314f9d2d6bc998ff2657905d097631e5648472cd39ce unknown_commands=0
2026-12-02 11:56:24 UTC  DONE  all conditions hold
2026-12-02 12:14:23 UTC  DONE  all conditions hold
```
