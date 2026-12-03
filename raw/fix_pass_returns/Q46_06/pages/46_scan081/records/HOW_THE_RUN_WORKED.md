# How the run worked: Q46_06_46_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_06_46_081

Page: cote 46, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 15:08:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:02:01 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=19
2026-12-03 15:03:56 UTC  CROP  P01 P01_c01.jpg scan_box=1155,41,1480,134 size=700x200
2026-12-03 15:03:57 UTC  CROP  P02 P02_c01.jpg scan_box=511,205,586,279 size=700x691
2026-12-03 15:03:57 UTC  CROP  P03 P03_c01.jpg scan_box=549,352,693,443 size=700x442
2026-12-03 15:03:57 UTC  CROP  P03 P03_c02.jpg scan_box=710,351,985,442 size=700x232
2026-12-03 15:03:57 UTC  CROP  P04 P04_c01.jpg scan_box=1427,436,1589,527 size=700x393
2026-12-03 15:03:57 UTC  CROP  P05 P05_c01.jpg scan_box=556,616,665,738 size=625x700
2026-12-03 15:03:58 UTC  CROP  P06 P06_c01.jpg scan_box=380,713,565,828 size=700x435
2026-12-03 15:03:58 UTC  CROP  P06 P06_c02.jpg scan_box=951,761,1134,878 size=700x448
2026-12-03 15:03:58 UTC  CROP  P06 P06_c03.jpg scan_box=402,870,508,965 size=700x627
2026-12-03 15:03:58 UTC  CROP  P08 P08_c01.jpg scan_box=1153,895,1407,997 size=700x281
2026-12-03 15:03:58 UTC  CROP  P09 P09_c01.jpg scan_box=1455,1099,1573,1173 size=700x439
2026-12-03 15:03:59 UTC  CROP  P10 P10_c01.jpg scan_box=606,1261,1117,1344 size=700x114
2026-12-03 15:03:59 UTC  CROP  P11 P11_c01.jpg scan_box=500,1358,784,1455 size=700x239
2026-12-03 15:03:59 UTC  CROP  P12 P12_c01.jpg scan_box=514,1448,715,1532 size=700x293
2026-12-03 15:03:59 UTC  CROP  P15 P15_c01.jpg scan_box=528,1781,721,1861 size=700x290
2026-12-03 15:03:59 UTC  CROP  P18 P18_c01.jpg scan_box=667,2052,832,2137 size=700x361
2026-12-03 15:04:00 UTC  CROP  P19 P19_c01.jpg scan_box=1211,2072,1312,2140 size=700x471
2026-12-03 15:05:22 UTC  READINGS  places=14 letters=25 seen_sha256=2d65bfda736ee3dbb20f6fc2f3a7c7772cd44ab10868c9776498ef9f757a88bf
2026-12-03 15:08:18 UTC  APPLY  places=14 changed=12 page_sha256=706b0fa180a50fe51828764718ac898b1fb556d49078f41fa91f3df2ff79ed7e answers_sha256=a745af8fe6859a79423b5d10f53368d364e0c544eb84231833a53e53dd827e02 unknown_commands=0
2026-12-03 15:08:19 UTC  DONE  all conditions hold
```
