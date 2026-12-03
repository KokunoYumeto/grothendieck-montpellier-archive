# How the run worked: Q47_02_47_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q47_02_47_010

Page: cote 47, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:07:32 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=23
2026-12-03 15:09:16 UTC  CROP  P01 P01_c01.jpg scan_box=876,25,1130,110 size=700x234
2026-12-03 15:09:16 UTC  CROP  P02 P02_c01.jpg scan_box=502,193,949,275 size=700x128
2026-12-03 15:09:17 UTC  CROP  P03 P03_c01.jpg scan_box=300,307,656,367 size=700x118
2026-12-03 15:09:17 UTC  CROP  P06 P06_c01.jpg scan_box=1079,491,1208,599 size=700x586
2026-12-03 15:09:17 UTC  CROP  P07 P07_c01.jpg scan_box=1277,512,1558,593 size=700x202
2026-12-03 15:09:17 UTC  CROP  P08 P08_c01.jpg scan_box=1065,621,1147,676 size=700x470
2026-12-03 15:09:18 UTC  CROP  P09 P09_c01.jpg scan_box=383,732,600,815 size=700x268
2026-12-03 15:09:18 UTC  CROP  P09 P09_c02.jpg scan_box=654,702,1191,792 size=700x117
2026-12-03 15:09:18 UTC  CROP  P10 P10_c01.jpg scan_box=295,814,843,937 size=700x157
2026-12-03 15:09:18 UTC  CROP  P10 P10_c02.jpg scan_box=742,1186,1141,1289 size=700x181
2026-12-03 15:09:18 UTC  CROP  P11 P11_c01.jpg scan_box=286,1449,366,1517 size=700x595
2026-12-03 15:09:19 UTC  CROP  P12 P12_c01.jpg scan_box=349,1428,601,1513 size=700x236
2026-12-03 15:09:19 UTC  CROP  P14 P14_c01.jpg scan_box=451,1474,1070,1593 size=700x135
2026-12-03 15:09:19 UTC  CROP  P15 P15_c01.jpg scan_box=357,1598,893,1685 size=700x114
2026-12-03 15:09:19 UTC  CROP  P16 P16_c01.jpg scan_box=325,1743,805,1836 size=700x136
2026-12-03 15:09:19 UTC  CROP  P17 P17_c01.jpg scan_box=755,1812,1117,1923 size=700x215
2026-12-03 15:09:20 UTC  CROP  P18 P18_c01.jpg scan_box=1417,1791,1582,1871 size=700x339
2026-12-03 15:09:20 UTC  CROP  P19 P19_c01.jpg scan_box=315,1942,482,2014 size=700x302
2026-12-03 15:09:20 UTC  CROP  P20 P20_c01.jpg scan_box=504,1941,571,2015 size=634x700
2026-12-03 15:09:20 UTC  CROP  P21 P21_c01.jpg scan_box=836,1937,925,1993 size=700x440
2026-12-03 15:09:20 UTC  CROP  P22 P22_c01.jpg scan_box=461,2004,723,2071 size=700x179
2026-12-03 15:09:21 UTC  CROP  P22 P22_c02.jpg scan_box=940,1942,1087,2048 size=700x505
2026-12-03 15:09:21 UTC  CROP  P23 P23_c01.jpg scan_box=719,2061,1022,2134 size=700x169
2026-12-03 15:09:21 UTC  CROP  P23 P23_c02.jpg scan_box=1023,2044,1377,2129 size=700x168
2026-12-03 15:10:39 UTC  CROP  P01 P01_c02.jpg scan_box=983,27,1048,98 size=641x700
2026-12-03 15:10:39 UTC  CROP  P02 P02_c02.jpg scan_box=856,197,916,273 size=553x700
2026-12-03 15:10:39 UTC  CROP  P23 P23_c03.jpg scan_box=325,2068,447,2125 size=700x327
2026-12-03 15:11:30 UTC  READINGS  places=20 letters=40 seen_sha256=ba74a9ea5052aebdcc7fe4eec4065a059262e1862b46fb42da63418c382cf8c4
2026-12-03 15:13:00 UTC  CROP  P02 P02_c03.jpg scan_box=209,220,276,290 size=670x700
2026-12-03 15:13:00 UTC  CROP  P14 P14_c02.jpg scan_box=898,1479,988,1549 size=700x544
2026-12-03 15:17:30 UTC  APPLY  places=20 changed=10 page_sha256=ed5aa214c520d353a92af043ebd4118a4c9201978927d49953b270221fc2aeb0 answers_sha256=bc85bde50dda61dd881feb1dd952765efaa3c399cb6e18a4733305629804677b unknown_commands=0
2026-12-03 15:17:30 UTC  DONE  all conditions hold
2026-12-03 15:27:18 UTC  DONE  all conditions hold
```
