# How the run worked: Q91_09_91_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_09_91_061

Page: cote 91, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: P07 (none (G01 x0.90)), P12 (none (G03 x0.74)), P15 (none (G03 x0.74)).

## The log

```
2026-12-02 12:28:34 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=29
2026-12-02 12:30:01 UTC  CROP  P01 P01_c01.jpg scan_box=217,16,615,93 size=700x135
2026-12-02 12:30:01 UTC  CROP  P02 P02_c01.jpg scan_box=791,137,1153,235 size=700x190
2026-12-02 12:30:02 UTC  CROP  P04 P04_c01.jpg scan_box=443,337,535,411 size=700x563
2026-12-02 12:30:02 UTC  CROP  P05 P05_c01.jpg scan_box=1422,326,1499,397 size=700x645
2026-12-02 12:30:02 UTC  CROP  P13 P13_c01.jpg scan_box=598,812,782,902 size=700x342
2026-12-02 12:30:02 UTC  CROP  P13 P13_c02.jpg scan_box=817,810,1019,915 size=700x364
2026-12-02 12:30:02 UTC  CROP  P14 P14_c01.jpg scan_box=1587,840,1729,921 size=700x399
2026-12-02 12:30:03 UTC  CROP  P16 P16_c01.jpg scan_box=561,1018,1265,1110 size=700x91
2026-12-02 12:30:03 UTC  CROP  P17 P17_c01.jpg scan_box=356,1203,679,1294 size=700x197
2026-12-02 12:30:03 UTC  CROP  P20 P20_c01.jpg scan_box=1063,1351,1160,1435 size=700x606
2026-12-02 12:30:03 UTC  CROP  P22 P22_c01.jpg scan_box=564,1656,626,1717 size=700x689
2026-12-02 12:30:03 UTC  CROP  P24 P24_c01.jpg scan_box=1122,1752,1181,1845 size=444x700
2026-12-02 12:30:04 UTC  CROP  P25 P25_c01.jpg scan_box=360,1868,627,1936 size=700x178
2026-12-02 12:30:04 UTC  CROP  P26 P26_c01.jpg scan_box=1314,1865,1691,1952 size=700x162
2026-12-02 12:30:04 UTC  CROP  P28 P28_c01.jpg scan_box=995,2059,1209,2140 size=700x265
2026-12-02 12:30:04 UTC  CROP  P29 P29_c01.jpg scan_box=358,2105,655,2212 size=700x252
2026-12-02 12:30:04 UTC  CROP  P30 P30_c01.jpg scan_box=1224,2131,1600,2210 size=700x147
2026-12-02 12:30:04 UTC  CROP  P31 P31_c01.jpg scan_box=72,667,375,926 size=700x598 on=G03
2026-12-02 12:30:05 UTC  CROP  P32 P32_c01.jpg scan_box=56,2060,341,2208 size=700x364 on=G05
2026-12-02 12:31:08 UTC  READINGS  places=21 letters=41 seen_sha256=b2c6f0a3b46131b008531d9fae34c4e7fc6fcb38c0802ac1c8fdc1766de6ca75
2026-12-02 12:32:57 UTC  CROP  P31 P31_c02.jpg scan_box=68,657,317,846 size=700x531 on=G03
2026-12-02 12:32:57 UTC  CROP  X01 X01_c01.jpg scan_box=354,1757,617,1850 size=700x248 on=G04
2026-12-02 12:34:38 UTC  APPLY  places=21 changed=12 page_sha256=baed1de40d8caa5cacb948774edbf08e58aec7b4d4f2e2c38c0ae0b0dc986330 answers_sha256=5e73952522b7b6447c82a016487c5588aaaf2b0bcc51981b180beac9adb5ac78 unknown_commands=0
2026-12-02 12:34:39 UTC  DONE  all conditions hold
2026-12-02 13:12:55 UTC  DONE  all conditions hold
```
