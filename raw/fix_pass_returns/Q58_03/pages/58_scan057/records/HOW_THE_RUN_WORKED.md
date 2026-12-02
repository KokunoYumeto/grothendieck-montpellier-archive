# How the run worked: Q58_03_58_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_03_58_057

Page: cote 58, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:56:09 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=18
2026-12-02 11:57:16 UTC  CROP  P01 P01_c01.jpg scan_box=254,150,320,219 size=670x700
2026-12-02 11:57:16 UTC  CROP  P02 P02_c01.jpg scan_box=850,149,907,220 size=562x700
2026-12-02 11:57:16 UTC  CROP  P03 P03_c01.jpg scan_box=477,221,537,288 size=627x700
2026-12-02 11:57:16 UTC  CROP  P04 P04_c01.jpg scan_box=1061,223,1121,290 size=627x700
2026-12-02 11:57:16 UTC  CROP  P05 P05_c01.jpg scan_box=1219,213,1321,304 size=700x625
2026-12-02 11:57:16 UTC  CROP  P06 P06_c01.jpg scan_box=1554,214,1616,284 size=620x700
2026-12-02 11:57:17 UTC  CROP  P07 P07_c01.jpg scan_box=669,290,738,360 size=690x700
2026-12-02 11:57:17 UTC  CROP  P08 P08_c01.jpg scan_box=259,363,352,433 size=700x527
2026-12-02 11:57:17 UTC  CROP  P09 P09_c01.jpg scan_box=376,365,437,424 size=700x677
2026-12-02 11:57:17 UTC  CROP  P10 P10_c01.jpg scan_box=437,365,553,448 size=700x501
2026-12-02 11:57:17 UTC  CROP  P11 P11_c01.jpg scan_box=556,333,715,407 size=700x326
2026-12-02 11:57:18 UTC  CROP  P12 P12_c01.jpg scan_box=1509,360,1617,435 size=700x486
2026-12-02 11:57:18 UTC  CROP  P13 P13_c01.jpg scan_box=865,486,907,565 size=372x700
2026-12-02 11:57:18 UTC  CROP  P14 P14_c01.jpg scan_box=1119,503,1182,567 size=689x700
2026-12-02 11:57:18 UTC  CROP  P15 P15_c01.jpg scan_box=1063,683,1163,734 size=700x357
2026-12-02 11:57:19 UTC  CROP  P16 P16_c01.jpg scan_box=215,807,324,1010 size=376x700
2026-12-02 11:57:19 UTC  CROP  P16 P16_c02.jpg scan_box=332,821,555,916 size=700x298
2026-12-02 11:57:19 UTC  CROP  P17 P17_c01.jpg scan_box=144,1041,430,1189 size=700x362 on=page.jpg
2026-12-02 11:57:19 UTC  CROP  P18 P18_c01.jpg scan_box=209,1501,371,1589 size=700x380
2026-12-02 11:57:19 UTC  CROP  P19 P19_c01.jpg scan_box=394,1568,554,1678 size=700x481
2026-12-02 11:57:20 UTC  CROP  P20 P20_c01.jpg scan_box=875,1168,1131,1267 size=700x271 on=G03
2026-12-02 11:57:20 UTC  CROP  P21 P21_c01.jpg scan_box=1506,1522,1660,1687 size=653x700
2026-12-02 11:57:20 UTC  CROP  P22 P22_c01.jpg scan_box=785,1660,1045,1759 size=700x267
2026-12-02 11:57:21 UTC  CROP  P22 P22_c02.jpg scan_box=1151,1671,1388,1782 size=700x328
2026-12-02 11:59:07 UTC  READINGS  places=22 letters=44 seen_sha256=fa3690477fac957307c652b97aaef29155cf07e45a9f65304a8d3cf99d56d930
2026-12-02 12:01:51 UTC  APPLY  places=22 changed=8 page_sha256=bf67fee68533ad32c4b04b8d945cf82f0d54fd8b620872b8190693e16ee88feb answers_sha256=886d58dfa5e6c63b890715b58055b2e2718c5c7c66dd3d0fe0d0d1b2092b5cdc unknown_commands=0
2026-12-02 12:01:51 UTC  DONE  all conditions hold
2026-12-02 12:13:44 UTC  APPLY  places=22 changed=8 page_sha256=bf67fee68533ad32c4b04b8d945cf82f0d54fd8b620872b8190693e16ee88feb answers_sha256=c2fd88f7859f0d4b933ad94e5c283d62fb58f77e6a1eb1356cb37719a39770c4 unknown_commands=0
2026-12-02 12:13:44 UTC  DONE  all conditions hold
2026-12-02 12:14:44 UTC  DONE  all conditions hold
```
