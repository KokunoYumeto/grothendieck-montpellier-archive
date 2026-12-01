# How the run worked: FIXS11_34_082

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS11_34_082

Page: cote 34, scan 82. Written by tools/done.py from out/progress.log, 2026-12-01 10:42:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:38:48 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=0
2026-12-01 10:39:26 UTC  CROP  P01 P01_c01.jpg scan_box=915,77,979,128 size=700x558
2026-12-01 10:39:26 UTC  CROP  P02 P02_c01.jpg scan_box=1467,87,1571,148 size=700x411
2026-12-01 10:39:27 UTC  CROP  P03 P03_c01.jpg scan_box=406,148,478,227 size=638x700
2026-12-01 10:39:28 UTC  CROP  P04 P04_c01.jpg scan_box=875,125,1096,206 size=700x257
2026-12-01 10:39:28 UTC  CROP  P05 P05_c01.jpg scan_box=1332,141,1561,221 size=700x245
2026-12-01 10:39:31 UTC  CROP  P06 P06_c01.jpg scan_box=774,210,1078,291 size=700x187
2026-12-01 10:39:32 UTC  CROP  P07 P07_c01.jpg scan_box=1218,217,1357,313 size=700x483
2026-12-01 10:39:32 UTC  CROP  P09 P09_c01.jpg scan_box=1407,269,1621,360 size=700x298
2026-12-01 10:39:33 UTC  CROP  P10 P10_c01.jpg scan_box=690,366,769,451 size=651x700
2026-12-01 10:39:33 UTC  CROP  P11 P11_c01.jpg scan_box=914,361,1187,454 size=700x238
2026-12-01 10:39:34 UTC  CROP  P12 P12_c01.jpg scan_box=267,471,349,539 size=700x580
2026-12-01 10:39:34 UTC  CROP  P13 P13_c01.jpg scan_box=359,471,516,546 size=700x334
2026-12-01 10:39:34 UTC  CROP  P14 P14_c01.jpg scan_box=1349,469,1657,534 size=700x148
2026-12-01 10:39:35 UTC  CROP  P16 P16_c01.jpg scan_box=982,533,1324,600 size=700x137
2026-12-01 10:39:35 UTC  CROP  P16 P16_c02.jpg scan_box=1293,518,1580,594 size=700x185
2026-12-01 10:39:36 UTC  CROP  P17 P17_c01.jpg scan_box=418,655,522,724 size=700x464
2026-12-01 10:39:36 UTC  CROP  P18 P18_c01.jpg scan_box=648,621,806,700 size=700x350
2026-12-01 10:39:37 UTC  CROP  P19 P19_c01.jpg scan_box=354,706,476,779 size=700x419
2026-12-01 10:39:37 UTC  CROP  P20 P20_c01.jpg scan_box=474,697,561,766 size=700x555
2026-12-01 10:39:37 UTC  CROP  P21 P21_c01.jpg scan_box=1212,696,1382,751 size=700x226
2026-12-01 10:39:38 UTC  CROP  P22 P22_c01.jpg scan_box=1564,690,1648,762 size=700x600
2026-12-01 10:39:38 UTC  CROP  P24 P24_c01.jpg scan_box=252,1457,315,1515 size=700x644
2026-12-01 10:40:47 UTC  READINGS  places=24 letters=41 seen_sha256=b7cda8c0c256c967d53d8c1c52907c021f9f46665bf328857de306a1a7f7cfac
2026-12-01 10:41:23 UTC  CROP  P21 P21_c02.jpg scan_box=1313,707,1396,746 size=700x329
2026-12-01 10:41:26 UTC  CROP  P07 P07_c02.jpg scan_box=1223,236,1290,305 size=680x700
2026-12-01 10:41:28 UTC  CROP  P24 P24_c02.jpg scan_box=254,1452,379,1527 size=700x420
2026-12-01 10:42:42 UTC  APPLY  places=24 changed=11 page_sha256=2167313c59f511f4c752c6702fc747c46ca835e8a0f463ed44f6b81f63b93aa8 answers_sha256=519d725cd967b01732319c08dea8e99f63b2bed408e0f9bb2b60d293a0df8612 unknown_commands=0
2026-12-01 10:42:42 UTC  DONE  all conditions hold
```
