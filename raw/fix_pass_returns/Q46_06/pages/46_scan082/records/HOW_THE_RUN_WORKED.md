# How the run worked: Q46_06_46_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_06_46_082

Page: cote 46, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:08:19 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=25
2026-12-03 15:09:41 UTC  CROP  P01 P01_c01.jpg scan_box=451,62,592,134 size=700x357
2026-12-03 15:09:42 UTC  CROP  P04 P04_c01.jpg scan_box=563,204,748,290 size=700x325
2026-12-03 15:09:42 UTC  CROP  P04 P04_c02.jpg scan_box=1100,199,1272,276 size=700x313
2026-12-03 15:09:42 UTC  CROP  P05 P05_c01.jpg scan_box=762,301,946,384 size=700x316
2026-12-03 15:09:42 UTC  CROP  P05 P05_c02.jpg scan_box=1116,301,1314,384 size=700x293
2026-12-03 15:09:43 UTC  CROP  P08 P08_c01.jpg scan_box=1070,627,1283,692 size=700x214
2026-12-03 15:09:43 UTC  CROP  P10 P10_c01.jpg scan_box=1437,783,1622,866 size=700x314
2026-12-03 15:09:43 UTC  CROP  P11 P11_c01.jpg scan_box=1112,871,1337,936 size=700x202
2026-12-03 15:09:43 UTC  CROP  P15 P15_c01.jpg scan_box=653,1118,765,1192 size=700x462
2026-12-03 15:09:44 UTC  CROP  P16 P16_c01.jpg scan_box=897,1115,1198,1199 size=700x195
2026-12-03 15:09:44 UTC  CROP  P18 P18_c01.jpg scan_box=963,1198,1205,1298 size=700x289
2026-12-03 15:09:44 UTC  CROP  P19 P19_c01.jpg scan_box=1149,1281,1471,1393 size=700x243
2026-12-03 15:09:44 UTC  CROP  P22 P22_c01.jpg scan_box=601,1572,1025,1671 size=700x163
2026-12-03 15:09:44 UTC  CROP  P22 P22_c02.jpg scan_box=914,1673,1065,1776 size=700x477
2026-12-03 15:09:45 UTC  CROP  P22 P22_c03.jpg scan_box=708,1767,962,1862 size=700x262
2026-12-03 15:09:45 UTC  CROP  P23 P23_c01.jpg scan_box=843,1867,1059,1968 size=700x327
2026-12-03 15:09:45 UTC  CROP  P25 P25_c01.jpg scan_box=1294,2039,1657,2124 size=700x164
2026-12-03 15:11:54 UTC  READINGS  places=13 letters=25 seen_sha256=7e83e1ec649ba01456125f2526f8c0164d896d8291101839ff529b25905fc9c9
2026-12-03 15:15:10 UTC  CROP  X01 X01_c01.jpg scan_box=532,1964,691,2060 size=700x423 on=G06
2026-12-03 15:17:09 UTC  APPLY  places=13 changed=14 page_sha256=7deffe8ed040b9140799dfd21b26ff0011898ea0d20184a784843186bbfe6ae1 answers_sha256=53b1c1bcef6da6bc3833ecfd872543598f67aa566b773195600b6733a8b3611c unknown_commands=0
2026-12-03 15:17:10 UTC  DONE  all conditions hold
```
