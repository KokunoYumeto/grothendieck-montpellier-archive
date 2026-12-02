# How the run worked: P79_27_79_257

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_27_79_257

Page: cote 79, scan 257. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:14 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=22
2026-12-02 08:25:05 UTC  CROP  P01 P01_c01.jpg scan_box=322,51,804,157 size=700x154
2026-12-02 08:25:05 UTC  CROP  P02 P02_c01.jpg scan_box=1191,430,1390,504 size=700x260
2026-12-02 08:25:05 UTC  CROP  P04 P04_c01.jpg scan_box=920,530,1063,589 size=700x289
2026-12-02 08:25:05 UTC  CROP  P05 P05_c01.jpg scan_box=331,628,844,715 size=700x119
2026-12-02 08:25:05 UTC  CROP  P06 P06_c01.jpg scan_box=933,719,1335,900 size=700x315
2026-12-02 08:25:06 UTC  CROP  P06 P06_c02.jpg scan_box=831,804,1081,923 size=700x333
2026-12-02 08:25:06 UTC  CROP  P06 P06_c03.jpg scan_box=527,1063,729,1139 size=700x263
2026-12-02 08:25:06 UTC  CROP  P06 P06_c04.jpg scan_box=757,1016,1333,1105 size=700x108
2026-12-02 08:25:06 UTC  CROP  P07 P07_c01.jpg scan_box=950,1093,1445,1179 size=700x122
2026-12-02 08:25:06 UTC  CROP  P10 P10_c01.jpg scan_box=1388,1276,1636,1371 size=700x268
2026-12-02 08:25:06 UTC  CROP  P13 P13_c01.jpg scan_box=318,1580,446,1673 size=700x509
2026-12-02 08:25:06 UTC  CROP  P14 P14_c01.jpg scan_box=1290,1516,1604,1601 size=700x189
2026-12-02 08:25:07 UTC  CROP  P16 P16_c01.jpg scan_box=1213,1574,1646,1643 size=700x112
2026-12-02 08:25:07 UTC  CROP  P17 P17_c01.jpg scan_box=1338,1700,1635,1802 size=700x240
2026-12-02 08:25:07 UTC  CROP  P18 P18_c01.jpg scan_box=291,1826,934,1955 size=700x140
2026-12-02 08:25:07 UTC  CROP  P20 P20_c01.jpg scan_box=1169,1903,1496,1984 size=700x173
2026-12-02 08:25:07 UTC  CROP  P21 P21_c01.jpg scan_box=540,2049,692,2120 size=700x327
2026-12-02 08:25:07 UTC  CROP  P22 P22_c01.jpg scan_box=327,2229,798,2310 size=700x120
2026-12-02 08:27:11 UTC  READINGS  places=15 letters=30 seen_sha256=be552a162ea5250c791d2ea05ab1690fc24646260fd2a28ce85f8094bdf3439f
2026-12-02 08:30:22 UTC  APPLY  places=15 changed=6 page_sha256=89f014eb9578d57916f8b95abd4331777660a018e1dba0a286e0f5a009809802 answers_sha256=a9864bd88e17cf1a66dc06df149b47f6b30be7e33674945aaa2798ba934e2a44 unknown_commands=0
2026-12-02 08:30:22 UTC  DONE  all conditions hold
2026-12-02 08:35:59 UTC  DONE  all conditions hold
```
