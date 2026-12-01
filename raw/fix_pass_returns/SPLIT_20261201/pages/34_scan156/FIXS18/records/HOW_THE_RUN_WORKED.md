# How the run worked: FIXS18_34_156

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS18_34_156

Page: cote 34, scan 156. Written by tools/done.py from out/progress.log, 2026-12-01 10:59:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:53:31 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=17
2026-12-01 10:54:16 UTC  CROP  P02 P02_c01.jpg scan_box=480,150,800,225 size=700x164
2026-12-01 10:54:16 UTC  CROP  P03 P03_c01.jpg scan_box=1234,206,1492,270 size=700x174
2026-12-01 10:54:17 UTC  CROP  P03 P03_c02.jpg scan_box=476,277,1494,346 size=700x47 on=G01
2026-12-01 10:54:17 UTC  CROP  P03 P03_c03.jpg scan_box=487,348,644,416 size=700x303 on=G02
2026-12-01 10:54:18 UTC  CROP  P04 P04_c01.jpg scan_box=476,442,830,510 size=700x134 on=G02
2026-12-01 10:54:18 UTC  CROP  P04 P04_c02.jpg scan_box=990,402,1553,502 size=700x124 on=G02
2026-12-01 10:54:19 UTC  CROP  P05 P05_c01.jpg scan_box=1200,445,1424,541 size=700x300
2026-12-01 10:54:19 UTC  CROP  P07 P07_c01.jpg scan_box=292,572,486,649 size=700x278
2026-12-01 10:54:20 UTC  CROP  P08 P08_c01.jpg scan_box=649,519,1096,585 size=700x103
2026-12-01 10:54:20 UTC  CROP  P10 P10_c01.jpg scan_box=1383,617,1480,688 size=700x512
2026-12-01 10:54:20 UTC  CROP  P11 P11_c01.jpg scan_box=514,714,792,799 size=700x214
2026-12-01 10:54:21 UTC  CROP  P12 P12_c01.jpg scan_box=1009,692,1314,784 size=700x211
2026-12-01 10:54:21 UTC  CROP  P17 P17_c01.jpg scan_box=1535,1075,1615,1148 size=700x639
2026-12-01 10:54:54 UTC  CROP  P01 P01_c01.jpg scan_box=1317,19,1672,140 size=700x239
2026-12-01 10:54:54 UTC  CROP  P03 P03_c04.jpg scan_box=477,277,972,350 size=700x103
2026-12-01 10:54:54 UTC  CROP  P03 P03_c05.jpg scan_box=968,255,1623,342 size=700x93
2026-12-01 10:54:55 UTC  CROP  P03 P03_c06.jpg scan_box=675,336,1518,417 size=700x67 on=G02
2026-12-01 10:54:55 UTC  CROP  P05 P05_c02.jpg scan_box=1130,449,1260,541 size=700x495
2026-12-01 10:54:55 UTC  CROP  P06 P06_c01.jpg scan_box=224,524,630,629 size=700x181
2026-12-01 10:54:56 UTC  CROP  P09 P09_c01.jpg scan_box=1066,517,1686,651 size=700x151
2026-12-01 10:54:56 UTC  CROP  P13 P13_c01.jpg scan_box=1231,679,1685,770 size=700x140
2026-12-01 10:54:57 UTC  CROP  P14 P14_c01.jpg scan_box=965,816,1071,876 size=700x396
2026-12-01 10:54:58 UTC  CROP  P15 P15_c01.jpg scan_box=1079,1014,1160,1065 size=700x441
2026-12-01 10:54:58 UTC  CROP  P16 P16_c01.jpg scan_box=1333,1078,1467,1200 size=700x637
2026-12-01 10:55:22 UTC  CROP  P03 P03_c07.jpg scan_box=681,342,1153,421 size=700x117 on=G02
2026-12-01 10:55:22 UTC  CROP  P03 P03_c08.jpg scan_box=1144,340,1508,415 size=700x144 on=G02
2026-12-01 10:55:23 UTC  CROP  P09 P09_c02.jpg scan_box=296,648,701,743 size=700x164
2026-12-01 10:55:23 UTC  CROP  P14 P14_c02.jpg scan_box=964,836,1071,905 size=700x451
2026-12-01 10:55:23 UTC  CROP  P17 P17_c02.jpg scan_box=1140,201,1231,271 size=700x538 on=G01
2026-12-01 10:56:05 UTC  READINGS  places=17 letters=25 seen_sha256=eb900940d5fea9d0f131d3fc4052c7b195e06675c0ccc62eeeb88418d33b43a1
2026-12-01 10:56:32 UTC  CROP  P03 P03_c09.jpg scan_box=503,226,833,289 size=700x134
2026-12-01 10:56:33 UTC  CROP  P06 P06_c02.jpg scan_box=305,527,627,593 size=700x143
2026-12-01 10:56:33 UTC  CROP  P08 P08_c02.jpg scan_box=1065,537,1154,608 size=700x558
2026-12-01 10:56:33 UTC  CROP  P08 P08_c03.jpg scan_box=649,527,811,587 size=700x259
2026-12-01 10:56:34 UTC  CROP  P11 P11_c02.jpg scan_box=652,715,741,772 size=700x448
2026-12-01 10:56:34 UTC  CROP  P13 P13_c02.jpg scan_box=1361,691,1555,750 size=700x213
2026-12-01 10:58:24 UTC  APPLY  places=17 changed=6 page_sha256=03a0dabb4eac7f7618d3ea7b2f9f75c0e22d6a0a9ffbcd4429937e749d852b63 answers_sha256=a7b6929ec4b197201ab5d687272352d0a779e57d323c2ba61c99682cca1d0dd8 unknown_commands=0
2026-12-01 10:59:12 UTC  DONE  all conditions hold
```
