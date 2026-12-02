# How the run worked: Q69_01_69_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_01_69_047

Page: cote 69, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:56:01 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=31
2026-12-02 08:56:56 UTC  CROP  P01 P01_c01.jpg scan_box=616,49,783,140 size=700x381
2026-12-02 08:56:57 UTC  CROP  P02 P02_c01.jpg scan_box=968,46,1152,148 size=700x388
2026-12-02 08:56:57 UTC  CROP  P03 P03_c01.jpg scan_box=1303,50,1444,149 size=700x491
2026-12-02 08:56:57 UTC  CROP  P04 P04_c01.jpg scan_box=1436,57,1531,148 size=700x671
2026-12-02 08:56:57 UTC  CROP  P05 P05_c01.jpg scan_box=299,115,524,212 size=700x302
2026-12-02 08:56:57 UTC  CROP  P06 P06_c01.jpg scan_box=513,103,888,179 size=700x142
2026-12-02 08:56:57 UTC  CROP  P07 P07_c01.jpg scan_box=594,143,889,203 size=700x142
2026-12-02 08:56:58 UTC  CROP  P11 P11_c01.jpg scan_box=665,337,840,434 size=700x388
2026-12-02 08:56:58 UTC  CROP  P12 P12_c01.jpg scan_box=999,341,1083,427 size=684x700
2026-12-02 08:56:58 UTC  CROP  P13 P13_c01.jpg scan_box=229,414,419,511 size=700x357
2026-12-02 08:56:58 UTC  CROP  P14 P14_c01.jpg scan_box=571,411,650,506 size=582x700
2026-12-02 08:56:58 UTC  CROP  P15 P15_c01.jpg scan_box=870,412,1074,507 size=700x326
2026-12-02 08:56:58 UTC  CROP  P16 P16_c01.jpg scan_box=1245,413,1348,505 size=700x625
2026-12-02 08:56:58 UTC  CROP  P17 P17_c01.jpg scan_box=399,518,644,600 size=700x234
2026-12-02 08:56:59 UTC  CROP  P18 P18_c01.jpg scan_box=828,518,922,603 size=700x633
2026-12-02 08:56:59 UTC  CROP  P19 P19_c01.jpg scan_box=434,614,584,673 size=700x275
2026-12-02 08:56:59 UTC  CROP  P20 P20_c01.jpg scan_box=588,810,830,878 size=700x197
2026-12-02 08:56:59 UTC  CROP  P21 P21_c01.jpg scan_box=1122,806,1408,871 size=700x159
2026-12-02 08:56:59 UTC  CROP  P22 P22_c01.jpg scan_box=699,888,790,969 size=700x623
2026-12-02 08:56:59 UTC  CROP  P23 P23_c01.jpg scan_box=791,890,1155,974 size=700x162
2026-12-02 08:57:00 UTC  CROP  P23 P23_c02.jpg scan_box=1138,889,1478,975 size=700x177
2026-12-02 08:57:00 UTC  CROP  P24 P24_c01.jpg scan_box=701,1023,1299,1106 size=700x97
2026-12-02 08:57:00 UTC  CROP  P26 P26_c01.jpg scan_box=779,1204,1100,1284 size=700x174
2026-12-02 08:57:00 UTC  CROP  P27 P27_c01.jpg scan_box=503,1283,908,1417 size=700x232
2026-12-02 08:57:00 UTC  CROP  P29 P29_c01.jpg scan_box=550,1501,1027,1626 size=700x183
2026-12-02 08:57:00 UTC  CROP  P30 P30_c01.jpg scan_box=656,1777,810,1848 size=700x323
2026-12-02 08:57:00 UTC  CROP  P32 P32_c01.jpg scan_box=1436,237,1521,445 size=286x700 on=page.jpg
2026-12-02 08:58:34 UTC  CROP  P03 P03_c02.jpg scan_box=1363,57,1452,156 size=629x700
2026-12-02 08:58:34 UTC  CROP  P29 P29_c02.jpg scan_box=769,1507,867,1616 size=629x700
2026-12-02 08:58:34 UTC  CROP  P24 P24_c02.jpg scan_box=891,1031,1225,1086 size=700x115
2026-12-02 08:58:35 UTC  CROP  P20 P20_c02.jpg scan_box=1021,1867,1444,2023 size=700x258 on=page.jpg
2026-12-02 08:59:37 UTC  READINGS  places=26 letters=49 seen_sha256=667a5ef90f27eed4aa18dbba6505aace98d130648b5e829de1e35c7a6e5921cc
2026-12-02 09:03:16 UTC  APPLY  places=26 changed=7 page_sha256=3951fa11c63981892cfadc220ae19a2acbe56745c0a29d0c5dfc25ac76998ced answers_sha256=bcc36a7b5c8a301c8a217db4cd30b482028942e99748fc91dae2f3d58c182fae unknown_commands=0
2026-12-02 09:03:16 UTC  DONE  all conditions hold
2026-12-02 09:06:21 UTC  APPLY  places=26 changed=7 page_sha256=3951fa11c63981892cfadc220ae19a2acbe56745c0a29d0c5dfc25ac76998ced answers_sha256=0aea5ce76edcdbca320890f86020c99cc074f1d7bccd2666c8cc1afe25accf41 unknown_commands=0
2026-12-02 09:06:21 UTC  DONE  all conditions hold
2026-12-02 09:12:31 UTC  DONE  all conditions hold
```
