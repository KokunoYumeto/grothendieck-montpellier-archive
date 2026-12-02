# How the run worked: Q128_02_128_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_02_128_009

Page: cote 128, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:42:33 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=26
2026-12-02 12:43:58 UTC  CROP  P01 P01_c01.jpg scan_box=623,98,711,153 size=700x438
2026-12-02 12:43:58 UTC  CROP  P03 P03_c01.jpg scan_box=855,171,952,272 size=672x700
2026-12-02 12:43:58 UTC  CROP  P04 P04_c01.jpg scan_box=396,332,524,400 size=700x372
2026-12-02 12:43:58 UTC  CROP  P15 P15_c01.jpg scan_box=1103,1276,1342,1397 size=700x354
2026-12-02 12:43:58 UTC  CROP  P16 P16_c01.jpg scan_box=723,1457,998,1543 size=700x219
2026-12-02 12:43:59 UTC  CROP  P18 P18_c01.jpg scan_box=724,1582,1324,1650 size=700x79
2026-12-02 12:43:59 UTC  CROP  P19 P19_c01.jpg scan_box=396,1731,533,1794 size=700x322
2026-12-02 12:43:59 UTC  CROP  P21 P21_c01.jpg scan_box=1428,1661,1610,1728 size=700x258
2026-12-02 12:43:59 UTC  CROP  P22 P22_c01.jpg scan_box=405,1811,595,1885 size=700x273
2026-12-02 12:43:59 UTC  CROP  P23 P23_c01.jpg scan_box=687,1779,1032,1863 size=700x170
2026-12-02 12:44:00 UTC  CROP  P24 P24_c01.jpg scan_box=1119,1789,1200,1853 size=700x553
2026-12-02 12:44:00 UTC  CROP  P25 P25_c01.jpg scan_box=1499,1759,1642,1835 size=700x372
2026-12-02 12:44:00 UTC  CROP  P26 P26_c01.jpg scan_box=1456,1832,1580,1936 size=700x587
2026-12-02 12:45:32 UTC  READINGS  places=15 letters=29 seen_sha256=deba9a2837f86629461e67caa583137218d4b1fa625514b1305cfe7fd788c378
2026-12-02 12:47:03 UTC  CROP  X01 X01_c01.jpg scan_box=523,1203,834,1314 size=700x250 on=G03
2026-12-02 12:47:03 UTC  CROP  P07 P07_c01.jpg scan_box=322,799,445,908 size=700x620
2026-12-02 12:47:04 UTC  CROP  P09 P09_c01.jpg scan_box=531,928,755,1053 size=700x391
2026-12-02 12:47:48 UTC  CROP  X02 X02_c01.jpg scan_box=550,938,654,1038 size=700x673 on=G02
2026-12-02 12:49:12 UTC  APPLY  places=15 changed=10 page_sha256=a9b8c0c3391e23e29cf211603306858fa5c33014dfac97e51cedbdc986be085d answers_sha256=c208055b4b33a8fc4c74ee5405c0136a76fa1ed6c338d5eb996d74ef76e4a286 unknown_commands=0
2026-12-02 12:49:12 UTC  DONE  all conditions hold
2026-12-02 13:14:56 UTC  DONE  all conditions hold
```
