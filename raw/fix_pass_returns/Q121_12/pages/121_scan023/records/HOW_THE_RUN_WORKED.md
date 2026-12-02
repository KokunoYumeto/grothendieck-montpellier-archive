# How the run worked: Q121_12_121_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_12_121_023

Page: cote 121, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:38 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=25
2026-12-02 09:18:40 UTC  CROP  P01 P01_c01.jpg scan_box=433,51,727,135 size=700x200
2026-12-02 09:18:40 UTC  CROP  P03 P03_c01.jpg scan_box=1467,181,1592,242 size=700x342
2026-12-02 09:18:40 UTC  CROP  P04 P04_c01.jpg scan_box=795,320,955,378 size=700x254
2026-12-02 09:18:40 UTC  CROP  P06 P06_c01.jpg scan_box=1244,483,1431,582 size=700x371
2026-12-02 09:18:40 UTC  CROP  P07 P07_c01.jpg scan_box=1081,584,1283,666 size=700x284
2026-12-02 09:18:40 UTC  CROP  P08 P08_c01.jpg scan_box=535,756,743,845 size=700x300
2026-12-02 09:18:41 UTC  CROP  P09 P09_c01.jpg scan_box=980,938,1379,1004 size=700x116
2026-12-02 09:18:41 UTC  CROP  P10 P10_c01.jpg scan_box=274,1094,736,1190 size=700x145
2026-12-02 09:18:41 UTC  CROP  P11 P11_c01.jpg scan_box=732,1073,923,1150 size=700x282
2026-12-02 09:18:41 UTC  CROP  P12 P12_c01.jpg scan_box=1318,1074,1475,1181 size=700x477
2026-12-02 09:18:41 UTC  CROP  P13 P13_c01.jpg scan_box=717,1266,1001,1376 size=700x271
2026-12-02 09:18:41 UTC  CROP  P16 P16_c01.jpg scan_box=298,1894,390,1973 size=700x601
2026-12-02 09:18:41 UTC  CROP  P17 P17_c01.jpg scan_box=299,1989,384,2053 size=700x527
2026-12-02 09:18:42 UTC  CROP  P19 P19_c01.jpg scan_box=1176,1955,1504,2032 size=700x164
2026-12-02 09:18:42 UTC  CROP  P22 P22_c01.jpg scan_box=623,2185,771,2257 size=700x341
2026-12-02 09:18:42 UTC  CROP  P24 P24_c01.jpg scan_box=631,2261,709,2328 size=700x601
2026-12-02 09:18:42 UTC  CROP  P25 P25_c01.jpg scan_box=1386,2246,1623,2333 size=700x257
2026-12-02 09:18:42 UTC  CROP  P26 P26_c01.jpg scan_box=26,633,275,947 size=555x700 on=G02
2026-12-02 09:19:46 UTC  READINGS  places=19 letters=38 seen_sha256=95e4abfe8b6ebbeeacaa340012b44d29303830636fe8b16c52af5f299db78fd4
2026-12-02 09:21:37 UTC  CROP  P20 P20_c01.jpg scan_box=351,2127,558,2203 size=700x257
2026-12-02 09:21:37 UTC  CROP  X01 X01_c01.jpg scan_box=1414,1075,1488,1197 size=425x700 on=G03
2026-12-02 09:22:57 UTC  APPLY-STOPPED  out/extra.tsv, row 1: the text under `before` stands 1 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 09:24:09 UTC  APPLY  places=19 changed=9 page_sha256=f1537cccc26f6719c57c1b9f58b63a6c7a9871effb488258afd94d245290220b answers_sha256=c340ab4bdfeedd491748a5510eb1184cef9ac6e3cd9a8c5be0c37b9f1eaf4e45 unknown_commands=0
2026-12-02 09:24:09 UTC  DONE  all conditions hold
2026-12-02 09:51:24 UTC  DONE  all conditions hold
```
