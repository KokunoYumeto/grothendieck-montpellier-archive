# How the run worked: Q101_01_101_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_01_101_004

Page: cote 101, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:31 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=15
2026-12-02 12:26:42 UTC  CROP  P01 P01_c01.jpg scan_box=270,65,547,168 size=700x260
2026-12-02 12:26:42 UTC  CROP  P03 P03_c01.jpg scan_box=303,242,673,399 size=700x297
2026-12-02 12:26:42 UTC  CROP  P03 P03_c02.jpg scan_box=1289,271,1564,398 size=700x323
2026-12-02 12:26:42 UTC  CROP  P04 P04_c01.jpg scan_box=417,395,732,468 size=700x162
2026-12-02 12:26:43 UTC  CROP  P05 P05_c01.jpg scan_box=910,510,1102,612 size=700x372
2026-12-02 12:26:43 UTC  CROP  P06 P06_c01.jpg scan_box=554,700,1032,820 size=700x176
2026-12-02 12:26:43 UTC  CROP  P06 P06_c02.jpg scan_box=1013,691,1539,787 size=700x128
2026-12-02 12:26:43 UTC  CROP  P07 P07_c01.jpg scan_box=43,623,351,848 size=700x511 on=page.jpg
2026-12-02 12:26:44 UTC  CROP  P08 P08_c01.jpg scan_box=255,585,366,712 size=612x700
2026-12-02 12:26:44 UTC  CROP  P09 P09_c01.jpg scan_box=145,905,237,972 size=700x510
2026-12-02 12:26:44 UTC  CROP  P10 P10_c01.jpg scan_box=240,938,352,1038 size=700x625
2026-12-02 12:26:44 UTC  CROP  P11 P11_c01.jpg scan_box=564,864,1058,979 size=700x163 on=G02
2026-12-02 12:26:44 UTC  CROP  P11 P11_c02.jpg scan_box=600,1035,1049,1151 size=700x181
2026-12-02 12:26:45 UTC  CROP  P12 P12_c01.jpg scan_box=130,1132,248,1255 size=672x700 on=page.jpg
2026-12-02 12:26:45 UTC  CROP  P13 P13_c01.jpg scan_box=94,1179,217,1408 size=376x700 on=page.jpg
2026-12-02 12:26:45 UTC  CROP  P14 P14_c01.jpg scan_box=627,1303,804,1418 size=700x455
2026-12-02 12:26:45 UTC  CROP  P14 P14_c02.jpg scan_box=867,1302,1034,1423 size=700x507
2026-12-02 12:26:46 UTC  CROP  P15 P15_c01.jpg scan_box=952,1436,1061,1559 size=620x700
2026-12-02 12:26:46 UTC  CROP  P17 P17_c01.jpg scan_box=891,1838,1137,1920 size=700x233
2026-12-02 12:26:46 UTC  CROP  P19 P19_c01.jpg scan_box=427,1954,1164,2064 size=700x104
2026-12-02 12:26:46 UTC  CROP  P20 P20_c01.jpg scan_box=1011,2055,1278,2128 size=700x191
2026-12-02 12:26:47 UTC  CROP  P21 P21_c01.jpg scan_box=1447,2154,1700,2211 size=700x158
2026-12-02 12:26:47 UTC  CROP  P22 P22_c01.jpg scan_box=23,256,304,651 size=498x700 on=page.jpg
2026-12-02 12:26:47 UTC  CROP  P23 P23_c01.jpg scan_box=1011,1128,1709,1346 size=700x219 on=G03
2026-12-02 12:26:47 UTC  CROP  P24 P24_c01.jpg scan_box=1442,1483,1703,1652 size=700x453 on=G04
2026-12-02 12:33:41 UTC  READINGS  places=22 letters=44 seen_sha256=96359d8ec377b6bd86bfb048721388c765789fb261d68c9ddba1bdc58ad88944
2026-12-02 12:36:14 UTC  CROP  P03 P03_c03.jpg scan_box=571,310,701,401 size=700x490
2026-12-02 12:36:14 UTC  CROP  P21 P21_c02.jpg scan_box=1479,2120,1712,2216 size=700x288
2026-12-02 12:37:23 UTC  CROP  X01 X01_c01.jpg scan_box=161,624,265,674 size=700x337 on=G02
2026-12-02 12:38:54 UTC  APPLY  places=22 changed=11 page_sha256=27b8f8fa1a48c8905172a4de02173205dccfa3e18f95315e2970785403da7677 answers_sha256=10751e811690798842743237e1961e5774dd05e0ab7ef67ac26a55a186b39232 unknown_commands=0
2026-12-02 12:38:54 UTC  DONE  all conditions hold
2026-12-02 12:55:13 UTC  DONE  all conditions hold
```
