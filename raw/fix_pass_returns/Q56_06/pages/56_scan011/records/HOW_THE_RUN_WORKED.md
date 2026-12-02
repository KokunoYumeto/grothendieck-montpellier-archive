# How the run worked: Q56_06_56_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_06_56_011

Page: cote 56, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:27 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=16
2026-12-02 12:21:58 UTC  CROP  P01 P01_c01.jpg scan_box=496,162,692,218 size=700x200
2026-12-02 12:21:58 UTC  CROP  P02 P02_c01.jpg scan_box=226,311,428,518 size=683x700
2026-12-02 12:21:58 UTC  CROP  P02 P02_c02.jpg scan_box=301,404,584,674 size=700x668 on=G02
2026-12-02 12:21:59 UTC  CROP  P04 P04_c01.jpg scan_box=1100,282,1573,393 size=700x164 on=page.jpg
2026-12-02 12:21:59 UTC  CROP  P05 P05_c01.jpg scan_box=719,516,1067,631 size=700x231
2026-12-02 12:21:59 UTC  CROP  P05 P05_c02.jpg scan_box=1362,512,1612,710 size=700x554
2026-12-02 12:21:59 UTC  CROP  P06 P06_c01.jpg scan_box=870,787,1024,854 size=700x305
2026-12-02 12:21:59 UTC  CROP  P09 P09_c01.jpg scan_box=1062,1149,1283,1240 size=700x288
2026-12-02 12:22:00 UTC  CROP  P11 P11_c01.jpg scan_box=1184,1244,1329,1310 size=700x319
2026-12-02 12:22:00 UTC  CROP  P12 P12_c01.jpg scan_box=256,1497,442,1673 size=700x662
2026-12-02 12:22:00 UTC  CROP  P13 P13_c01.jpg scan_box=1333,1396,1672,1530 size=700x277 on=page.jpg
2026-12-02 12:22:00 UTC  CROP  P14 P14_c01.jpg scan_box=727,1668,1061,1796 size=700x268
2026-12-02 12:22:00 UTC  CROP  P15 P15_c01.jpg scan_box=1264,1565,1499,1731 size=700x494
2026-12-02 12:22:01 UTC  CROP  P16 P16_c01.jpg scan_box=525,1792,981,1932 size=700x215
2026-12-02 12:22:01 UTC  CROP  P16 P16_c02.jpg scan_box=1318,1775,1526,1944 size=700x569
2026-12-02 12:22:01 UTC  CROP  P17 P17_c01.jpg scan_box=339,1872,590,2098 size=700x630 on=page.jpg
2026-12-02 12:22:01 UTC  CROP  P19 P19_c01.jpg scan_box=380,1905,558,2072 size=700x657
2026-12-02 12:22:01 UTC  CROP  X01 X01_c01.jpg scan_box=224,1264,456,1382 size=700x356 on=G04
2026-12-02 12:22:02 UTC  CROP  X01 X01_c02.jpg scan_box=809,1252,1081,1350 size=700x252 on=G04
2026-12-02 12:24:05 UTC  READINGS  places=14 letters=26 seen_sha256=ec7a0f804db40948a88ffc66ca5863d7a084a8a557db934182845d98209297b9
2026-12-02 12:25:29 UTC  CROP  P17 P17_c02.jpg scan_box=221,420,289,498 size=610x700 on=G01
2026-12-02 12:25:30 UTC  CROP  P19 P19_c02.jpg scan_box=657,1811,974,1893 size=700x181 on=G06
2026-12-02 12:25:30 UTC  CROP  P13 P13_c02.jpg scan_box=895,1451,1422,1530 size=700x105 on=G05
2026-12-02 12:26:47 UTC  READINGS  places=14 letters=26 seen_sha256=266192a66cc04d9bbb638cb4f913a0a8471abc188e37346056fcee0d0c85357c
2026-12-02 12:28:03 UTC  APPLY  places=14 changed=8 page_sha256=5ca87ece0d1c492d2eddba95818482a778c193fd44da0731a2d708e86e5af794 answers_sha256=c1ced423701eb3fc5a7a35d3b61725c93f2b059ce7dc5ef079e03f5e57c4f312 unknown_commands=0
2026-12-02 12:28:03 UTC  DONE  all conditions hold
2026-12-02 12:52:04 UTC  APPLY  places=14 changed=8 page_sha256=f27b86907f866ca3c41dea419c5780a0a1ad345714c61e5ff6642894a37637e6 answers_sha256=208056b7c0f12a5cf159e7836d5746698239b2b8fe5170e1fd943341539918c8 unknown_commands=0
2026-12-02 12:52:04 UTC  DONE  all conditions hold
2026-12-02 12:59:21 UTC  DONE  all conditions hold
```
