# How the run worked: MT34A_34_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run MT34A_34_118

Page: cote 34, scan 118. Written by tools/done.py from out/progress.log, 2026-12-01 14:48:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:29:29 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=8
2026-12-01 14:29:45 UTC  CROP  P01 P01_c01.jpg scan_box=492,71,802,151 size=700x181
2026-12-01 14:29:45 UTC  CROP  P01 P01_c02.jpg scan_box=808,76,1207,150 size=700x130
2026-12-01 14:29:46 UTC  CROP  P03 P03_c01.jpg scan_box=475,260,651,319 size=700x235
2026-12-01 14:29:47 UTC  CROP  P04 P04_c01.jpg scan_box=1011,204,1366,300 size=700x189
2026-12-01 14:29:48 UTC  CROP  P11 P11_c01.jpg scan_box=869,846,1079,897 size=700x170
2026-12-01 14:29:48 UTC  CROP  P12 P12_c01.jpg scan_box=506,941,848,1008 size=700x137
2026-12-01 14:29:49 UTC  CROP  P12 P12_c02.jpg scan_box=1168,908,1392,982 size=700x231
2026-12-01 14:29:50 UTC  CROP  P12 P12_c03.jpg scan_box=511,1025,980,1102 size=700x115
2026-12-01 14:29:50 UTC  CROP  P13 P13_c01.jpg scan_box=259,1154,759,1253 size=700x139
2026-12-01 14:29:51 UTC  CROP  P13 P13_c02.jpg scan_box=710,1157,1226,1265 size=700x147
2026-12-01 14:29:52 UTC  CROP  P13 P13_c03.jpg scan_box=1204,1150,1624,1257 size=700x178
2026-12-01 14:29:53 UTC  CROP  P13 P13_c04.jpg scan_box=269,1265,775,1364 size=700x137
2026-12-01 14:29:53 UTC  CROP  P13 P13_c05.jpg scan_box=746,1221,1612,1335 size=700x92
2026-12-01 14:29:54 UTC  CROP  P13 P13_c06.jpg scan_box=293,1359,799,1465 size=700x147
2026-12-01 14:29:55 UTC  CROP  P13 P13_c07.jpg scan_box=797,1333,1455,1440 size=700x114
2026-12-01 14:30:08 UTC  CROP  P13 P13_c08.jpg scan_box=348,1441,970,1532 size=700x102
2026-12-01 14:30:09 UTC  CROP  P13 P13_c09.jpg scan_box=962,1421,1610,1523 size=700x110
2026-12-01 14:30:09 UTC  CROP  P14 P14_c01.jpg scan_box=373,1569,961,1648 size=700x94
2026-12-01 14:30:10 UTC  CROP  P14 P14_c02.jpg scan_box=951,1544,1607,1636 size=700x98
2026-12-01 14:30:11 UTC  CROP  P14 P14_c03.jpg scan_box=310,1652,909,1732 size=700x93
2026-12-01 14:30:11 UTC  CROP  P14 P14_c04.jpg scan_box=909,1666,1522,1761 size=700x108
2026-12-01 14:30:12 UTC  CROP  P14 P14_c05.jpg scan_box=308,1762,872,1835 size=700x91
2026-12-01 14:30:13 UTC  CROP  P14 P14_c06.jpg scan_box=879,1735,1494,1817 size=700x93
2026-12-01 14:30:13 UTC  CROP  P17 P17_c01.jpg scan_box=562,2001,1049,2079 size=700x112
2026-12-01 14:30:32 UTC  READINGS  places=8 letters=15 seen_sha256=f3cea41678a798fc83f2a8b3a6901c5cc36293e56b72c8c0e1ac90ec5822b3e1
2026-12-01 14:31:37 UTC  APPLY  places=8 changed=5 page_sha256=ceba81206f55720f1d2da69e76cde1397a104157c518dcf2b816c935b1b8f737 answers_sha256=547d7c88d98e575b1c8632df844a423967103fc8de14157512090dddd9c19f88 unknown_commands=0
2026-12-01 14:31:39 UTC  DONE  all conditions hold
2026-12-01 14:47:52 UTC  APPLY  places=8 changed=5 page_sha256=ceba81206f55720f1d2da69e76cde1397a104157c518dcf2b816c935b1b8f737 answers_sha256=c5a694251a9436234c736422670f4234e5cd51de475fc510fa7662e5f90e6c50 unknown_commands=0
2026-12-01 14:47:53 UTC  DONE  all conditions hold
2026-12-01 14:48:08 UTC  DONE  all conditions hold
```
