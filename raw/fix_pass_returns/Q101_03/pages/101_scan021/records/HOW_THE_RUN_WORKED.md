# How the run worked: Q101_03_101_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_03_101_021

Page: cote 101, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:05:41 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=22
2026-12-02 12:07:15 UTC  CROP  P01 P01_c01.jpg scan_box=274,71,427,139 size=700x311
2026-12-02 12:07:15 UTC  CROP  P03 P03_c01.jpg scan_box=477,325,880,397 size=700x125
2026-12-02 12:07:15 UTC  CROP  P04 P04_c01.jpg scan_box=878,400,982,469 size=700x464
2026-12-02 12:07:16 UTC  CROP  P05 P05_c01.jpg scan_box=314,522,481,603 size=700x340
2026-12-02 12:07:16 UTC  CROP  P06 P06_c01.jpg scan_box=899,515,1045,595 size=700x384
2026-12-02 12:07:16 UTC  CROP  P08 P08_c01.jpg scan_box=1278,514,1386,612 size=700x635
2026-12-02 12:07:16 UTC  CROP  P09 P09_c01.jpg scan_box=1371,531,1613,606 size=700x217
2026-12-02 12:07:16 UTC  CROP  P09 P09_c02.jpg scan_box=332,615,610,708 size=700x234
2026-12-02 12:07:17 UTC  CROP  P10 P10_c01.jpg scan_box=333,800,725,1001 size=700x359
2026-12-02 12:07:17 UTC  CROP  P11 P11_c01.jpg scan_box=1319,875,1442,937 size=700x353
2026-12-02 12:07:17 UTC  CROP  P12 P12_c01.jpg scan_box=534,1011,854,1088 size=700x168
2026-12-02 12:07:17 UTC  CROP  P13 P13_c01.jpg scan_box=840,1011,1117,1085 size=700x187
2026-12-02 12:07:17 UTC  CROP  P14 P14_c01.jpg scan_box=1463,972,1686,1087 size=700x361
2026-12-02 12:07:17 UTC  CROP  P15 P15_c01.jpg scan_box=640,1197,1289,1284 size=700x94
2026-12-02 12:07:18 UTC  CROP  P15 P15_c02.jpg scan_box=639,1283,1065,1374 size=700x150
2026-12-02 12:07:18 UTC  CROP  P18 P18_c01.jpg scan_box=1299,1515,1397,1578 size=700x450
2026-12-02 12:07:18 UTC  CROP  P19 P19_c01.jpg scan_box=1272,1734,1502,1815 size=700x247
2026-12-02 12:07:18 UTC  CROP  P20 P20_c01.jpg scan_box=648,1858,972,2013 size=700x335
2026-12-02 12:07:18 UTC  CROP  P21 P21_c01.jpg scan_box=693,2014,1512,2093 size=700x68
2026-12-02 12:08:23 UTC  READINGS  places=18 letters=33 seen_sha256=9a6ea2a5069409a7b0b42ae18d5b363565eb59284f2d76e568fd2722d1a881f5
2026-12-02 12:09:38 UTC  CROP  P23 P23_c01.jpg scan_box=309,1445,360,1586 size=253x700 on=G04
2026-12-02 12:09:38 UTC  CROP  P03 P03_c02.jpg scan_box=259,389,354,723 size=199x700 on=page.jpg
2026-12-02 12:09:38 UTC  CROP  X01 X01_c01.jpg scan_box=1574,88,1691,170 size=700x491 on=G01
2026-12-02 12:09:38 UTC  CROP  P15 P15_c03.jpg scan_box=783,1281,938,1365 size=700x379
2026-12-02 12:11:52 UTC  APPLY  places=18 changed=5 page_sha256=6f58e59c6def5e423f2f748cd464e2729339eedcded8d5ad4155525ec6888f36 answers_sha256=603c668fd0e904e199c35cfbdda82abd6f235818abb814eefc833f82d756aa6f unknown_commands=0
2026-12-02 12:11:52 UTC  DONE  all conditions hold
2026-12-02 12:14:24 UTC  DONE  all conditions hold
```
