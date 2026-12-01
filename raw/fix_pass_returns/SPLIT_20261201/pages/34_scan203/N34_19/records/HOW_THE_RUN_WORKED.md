# How the run worked: N34_19_34_203

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_19_34_203

Page: cote 34, scan 203. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 17:55:31 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=8
2026-12-01 17:56:34 UTC  CROP  P01 P01_c01.jpg scan_box=913,24,1263,112 size=700x176
2026-12-01 17:56:34 UTC  CROP  P02 P02_c01.jpg scan_box=1430,15,1760,112 size=700x206
2026-12-01 17:56:35 UTC  CROP  P06 P06_c01.jpg scan_box=780,251,1023,319 size=700x196
2026-12-01 17:56:35 UTC  CROP  P06 P06_c02.jpg scan_box=1017,248,1485,323 size=700x112
2026-12-01 17:56:35 UTC  CROP  P11 P11_c01.jpg scan_box=280,593,475,677 size=700x302
2026-12-01 17:56:36 UTC  CROP  P12 P12_c01.jpg scan_box=502,826,909,942 size=700x200
2026-12-01 17:56:37 UTC  CROP  P12 P12_c02.jpg scan_box=914,838,1273,924 size=700x168
2026-12-01 17:56:38 UTC  CROP  P13 P13_c01.jpg scan_box=705,1012,920,1103 size=700x296
2026-12-01 17:56:38 UTC  CROP  P13 P13_c02.jpg scan_box=1293,991,1549,1098 size=700x293
2026-12-01 17:56:38 UTC  CROP  P16 P16_c01.jpg scan_box=800,1267,1179,1440 size=700x320
2026-12-01 17:56:39 UTC  CROP  P16 P16_c02.jpg scan_box=1158,1305,1615,1420 size=700x176
2026-12-01 17:56:39 UTC  CROP  P21 P21_c01.jpg scan_box=23,180,496,582 size=700x595 on=page.jpg
2026-12-01 17:56:39 UTC  CROP  P21 P21_c02.jpg scan_box=15,283,461,582 size=700x469 on=page.jpg
2026-12-01 17:57:47 UTC  READINGS  places=8 letters=15 seen_sha256=6a07cfd9c00e3b13b2de698a579910e5fabee4d12dbf97e85c93d22e91921e2b
2026-12-01 17:59:10 UTC  CROP  P06 P06_c03.jpg scan_box=720,161,1283,326 size=700x205 on=page.jpg
2026-12-01 17:59:11 UTC  CROP  P13 P13_c03.jpg scan_box=787,1025,887,1094 size=700x483
2026-12-01 18:01:40 UTC  APPLY  places=8 changed=7 page_sha256=19df304fea6b840de96d232d524dc7709887acb8609a035e68020425d303cc4b answers_sha256=1f5330876dd53bfead3c0ffefe63f14de114d38143de5b8affa7d04eb5e38c78 unknown_commands=0
2026-12-01 18:01:41 UTC  DONE  all conditions hold
2026-12-01 18:26:45 UTC  DONE  all conditions hold
```
