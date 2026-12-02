# How the run worked: Q90_02_90_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_02_90_022

Page: cote 90, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:48 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=32
2026-12-02 11:54:24 UTC  CROP  P01 P01_c01.jpg scan_box=127,51,309,149 size=700x377
2026-12-02 11:54:35 UTC  CROP  P02 P02_c01.jpg scan_box=815,23,1318,146 size=700x171
2026-12-02 11:54:35 UTC  CROP  P04 P04_c01.jpg scan_box=202,149,531,252 size=700x219
2026-12-02 11:54:36 UTC  CROP  P05 P05_c01.jpg scan_box=619,247,732,351 size=700x644
2026-12-02 11:54:36 UTC  CROP  P06 P06_c01.jpg scan_box=1156,383,1394,488 size=700x309
2026-12-02 11:54:37 UTC  CROP  P07 P07_c01.jpg scan_box=229,505,404,607 size=700x408
2026-12-02 11:54:37 UTC  CROP  P08 P08_c01.jpg scan_box=566,497,744,595 size=700x385
2026-12-02 11:54:38 UTC  CROP  P09 P09_c01.jpg scan_box=823,511,908,598 size=684x700
2026-12-02 11:54:38 UTC  CROP  P10 P10_c01.jpg scan_box=821,577,1168,673 size=700x194
2026-12-02 11:54:38 UTC  CROP  P12 P12_c01.jpg scan_box=265,702,455,773 size=700x262
2026-12-02 11:54:39 UTC  CROP  P15 P15_c01.jpg scan_box=1392,688,1590,774 size=700x304
2026-12-02 11:54:39 UTC  CROP  P16 P16_c01.jpg scan_box=259,794,804,889 size=700x122
2026-12-02 11:54:39 UTC  CROP  P17 P17_c01.jpg scan_box=262,903,853,978 size=700x89
2026-12-02 11:54:40 UTC  CROP  P17 P17_c02.jpg scan_box=903,888,1343,975 size=700x138
2026-12-02 11:54:41 UTC  CROP  P18 P18_c01.jpg scan_box=377,1003,641,1082 size=700x209
2026-12-02 11:54:41 UTC  CROP  P19 P19_c01.jpg scan_box=391,1055,582,1189 size=700x491
2026-12-02 11:54:41 UTC  CROP  P20 P20_c01.jpg scan_box=1043,1095,1223,1177 size=700x319
2026-12-02 11:54:42 UTC  CROP  P21 P21_c01.jpg scan_box=1329,1103,1521,1180 size=700x281
2026-12-02 11:54:43 UTC  CROP  P22 P22_c01.jpg scan_box=272,1192,419,1278 size=700x410
2026-12-02 11:54:43 UTC  CROP  P23 P23_c01.jpg scan_box=1331,1184,1471,1252 size=700x340
2026-12-02 11:54:43 UTC  CROP  P24 P24_c01.jpg scan_box=231,1379,703,1516 size=700x203 on=page.jpg
2026-12-02 11:54:44 UTC  CROP  P31 P31_c01.jpg scan_box=564,1878,774,1960 size=700x273
2026-12-02 11:54:44 UTC  CROP  P32 P32_c01.jpg scan_box=666,2031,792,2104 size=700x406
2026-12-02 11:57:09 UTC  READINGS  places=24 letters=48 seen_sha256=adc6dd14bf77ecf0cad83d9d8dbf7228184a8827dd41a08d89827e45308595af
2026-12-02 11:59:24 UTC  CROP  X01 X01_c01.jpg scan_box=267,998,644,1082 size=700x156 on=G02
2026-12-02 11:59:24 UTC  CROP  P24 P24_c02.jpg scan_box=459,1396,609,1475 size=700x369 on=G04
2026-12-02 11:59:24 UTC  CROP  P11 P11_c01.jpg scan_box=1441,595,1564,695 size=700x569 on=G02
2026-12-02 11:59:24 UTC  CROP  X02 X02_c01.jpg scan_box=874,248,1276,353 size=700x183 on=G01
2026-12-02 12:03:18 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 12:04:40 UTC  APPLY  places=24 changed=11 page_sha256=b015a55f54725ea95aeb3675b6cb036144e95c4cad3a0340961793aba580a5ca answers_sha256=cb5f7dc29cba34fcdf32885ab317228eaf5f8f19bb001cd721f3a17b429989e4 unknown_commands=0
2026-12-02 12:04:40 UTC  DONE  all conditions hold
2026-12-02 12:06:53 UTC  DONE  all conditions hold
```
