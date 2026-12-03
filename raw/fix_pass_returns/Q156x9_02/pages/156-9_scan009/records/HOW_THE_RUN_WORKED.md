# How the run worked: Q156x9_02_156-9_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_02_156-9_009

Page: cote 156-9, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 09:57:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:53:14 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=29
2026-12-03 09:54:15 UTC  CROP  P01 P01_c01.jpg scan_box=251,67,426,143 size=700x304
2026-12-03 09:54:16 UTC  CROP  P03 P03_c01.jpg scan_box=1021,114,1362,216 size=700x209
2026-12-03 09:54:16 UTC  CROP  P06 P06_c01.jpg scan_box=267,292,515,387 size=700x268
2026-12-03 09:54:16 UTC  CROP  P07 P07_c01.jpg scan_box=716,401,887,462 size=700x250
2026-12-03 09:54:16 UTC  CROP  P08 P08_c01.jpg scan_box=1199,432,1396,505 size=700x259
2026-12-03 09:54:16 UTC  CROP  P10 P10_c01.jpg scan_box=733,704,1122,803 size=700x178
2026-12-03 09:54:16 UTC  CROP  P14 P14_c01.jpg scan_box=648,1264,791,1352 size=700x431
2026-12-03 09:54:17 UTC  CROP  P16 P16_c01.jpg scan_box=1194,1400,1570,1502 size=700x190
2026-12-03 09:54:17 UTC  CROP  P17 P17_c01.jpg scan_box=281,1507,546,1607 size=700x264
2026-12-03 09:54:17 UTC  CROP  P20 P20_c01.jpg scan_box=1563,1631,1663,1722 size=700x637
2026-12-03 09:54:46 UTC  CROP  P03 P03_c02.jpg scan_box=271,232,480,302 size=700x234
2026-12-03 09:54:46 UTC  CROP  P21 P21_c01.jpg scan_box=611,1763,985,1882 size=700x223
2026-12-03 09:54:46 UTC  CROP  P21 P21_c02.jpg scan_box=990,1756,1414,1858 size=700x168
2026-12-03 09:54:46 UTC  CROP  P21 P21_c03.jpg scan_box=790,1918,1302,2034 size=700x159
2026-12-03 09:54:46 UTC  CROP  P22 P22_c01.jpg scan_box=425,2061,645,2137 size=700x242
2026-12-03 09:54:46 UTC  CROP  P24 P24_c01.jpg scan_box=1394,2029,1501,2118 size=700x582
2026-12-03 09:54:46 UTC  CROP  P25 P25_c01.jpg scan_box=1557,2032,1631,2106 size=700x700
2026-12-03 09:54:47 UTC  CROP  P27 P27_c01.jpg scan_box=645,2154,807,2213 size=700x255
2026-12-03 09:54:47 UTC  CROP  P28 P28_c01.jpg scan_box=1192,2187,1280,2259 size=700x573
2026-12-03 09:54:47 UTC  CROP  X01 X01_c01.jpg scan_box=1160,2135,1270,2185 size=700x318 on=G05
2026-12-03 09:54:47 UTC  CROP  P19 P19_c01.jpg scan_box=1461,1565,1584,1623 size=700x330
2026-12-03 09:55:40 UTC  READINGS  places=18 letters=34 seen_sha256=7267f200b23a37c4b1084922d6e24347bef4194602da354d7c62c8c686f1c701
2026-12-03 09:57:34 UTC  APPLY  places=18 changed=8 page_sha256=9a314c916fe6f3e7039c1592b2f771571b7c930b52fe9c9890830f0341090903 answers_sha256=4016756e59f67ee695b5616894e123b52f63e9b5a7b6a5312e4ac905b79b1057 unknown_commands=0
2026-12-03 09:57:34 UTC  DONE  all conditions hold
```
