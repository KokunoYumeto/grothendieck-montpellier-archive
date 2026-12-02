# How the run worked: Q27_06_27_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_06_27_035

Page: cote 27, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:53:57 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=27
2026-12-02 08:55:12 UTC  CROP  P02 P02_c01.jpg scan_box=689,156,1184,230 size=700x105
2026-12-02 08:55:13 UTC  CROP  P03 P03_c01.jpg scan_box=886,227,1031,291 size=700x309
2026-12-02 08:55:13 UTC  CROP  P05 P05_c01.jpg scan_box=441,322,557,389 size=700x404
2026-12-02 08:55:13 UTC  CROP  P07 P07_c01.jpg scan_box=1233,421,1309,482 size=700x562
2026-12-02 08:55:13 UTC  CROP  P08 P08_c01.jpg scan_box=514,509,794,573 size=700x160
2026-12-02 08:55:13 UTC  CROP  P10 P10_c01.jpg scan_box=297,723,416,802 size=700x465
2026-12-02 08:55:13 UTC  CROP  P15 P15_c01.jpg scan_box=437,939,554,1032 size=700x556
2026-12-02 08:55:14 UTC  CROP  P16 P16_c01.jpg scan_box=998,929,1239,993 size=700x186
2026-12-02 08:55:14 UTC  CROP  P17 P17_c01.jpg scan_box=1392,926,1572,1006 size=700x311
2026-12-02 08:55:14 UTC  CROP  P18 P18_c01.jpg scan_box=1356,867,1632,930 size=700x160
2026-12-02 08:55:14 UTC  CROP  P19 P19_c01.jpg scan_box=450,994,658,1090 size=700x323
2026-12-02 08:55:14 UTC  CROP  P20 P20_c01.jpg scan_box=306,1059,897,1116 size=700x68
2026-12-02 08:55:15 UTC  CROP  P21 P21_c01.jpg scan_box=728,1197,1080,1299 size=700x203
2026-12-02 08:55:15 UTC  CROP  P22 P22_c01.jpg scan_box=1061,1408,1432,1488 size=700x151
2026-12-02 08:55:15 UTC  CROP  P23 P23_c01.jpg scan_box=614,1579,1017,1763 size=700x320
2026-12-02 08:55:15 UTC  CROP  P24 P24_c01.jpg scan_box=774,1405,849,1453 size=700x448
2026-12-02 08:55:15 UTC  CROP  P25 P25_c01.jpg scan_box=929,1794,1102,1863 size=700x279
2026-12-02 08:55:15 UTC  CROP  P26 P26_c01.jpg scan_box=767,1987,1114,2073 size=700x173
2026-12-02 08:55:16 UTC  CROP  P27 P27_c01.jpg scan_box=1389,2016,1614,2094 size=700x243
2026-12-02 08:55:16 UTC  CROP  P28 P28_c01.jpg scan_box=387,2094,725,2144 size=700x104 on=G05
2026-12-02 08:56:50 UTC  READINGS  places=20 letters=38 seen_sha256=0770a5ff6ad02b3a819a06521bfd1b46b9c78f319400c0466fe114d8b7743c8d
2026-12-02 08:58:37 UTC  CROP  P22 P22_c02.jpg scan_box=801,1375,1175,1541 size=700x311
2026-12-02 08:58:37 UTC  CROP  P22 P22_c03.jpg scan_box=1253,1465,1631,1545 size=700x148
2026-12-02 08:58:37 UTC  CROP  P21 P21_c02.jpg scan_box=533,1125,1013,1214 size=700x130
2026-12-02 09:00:06 UTC  APPLY  places=20 changed=7 page_sha256=6658d63c5e5267221fb4c107047ee3732166e55b7fbb812c6f29a5517a333e6b answers_sha256=be699c167d34b136759bcb2d68e1df7be66acf325e7d16b5385c3a7ac44c17b5 unknown_commands=0
2026-12-02 09:00:06 UTC  DONE  all conditions hold
2026-12-02 09:24:35 UTC  DONE  all conditions hold
```
