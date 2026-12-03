# How the run worked: Q137_08_137_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_08_137_032

Page: cote 137, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 14:16:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:10:14 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=22
2026-12-03 14:11:24 UTC  CROP  P01 P01_c01.jpg scan_box=665,91,792,155 size=700x353
2026-12-03 14:11:24 UTC  CROP  P02 P02_c01.jpg scan_box=286,533,527,614 size=700x235
2026-12-03 14:11:24 UTC  CROP  P03 P03_c01.jpg scan_box=912,517,1412,612 size=700x133
2026-12-03 14:11:24 UTC  CROP  P04 P04_c01.jpg scan_box=1051,693,1142,764 size=700x546
2026-12-03 14:11:24 UTC  CROP  P05 P05_c01.jpg scan_box=599,802,701,876 size=700x508
2026-12-03 14:11:25 UTC  CROP  P06 P06_c01.jpg scan_box=1018,782,1102,853 size=700x592
2026-12-03 14:11:25 UTC  CROP  P08 P08_c01.jpg scan_box=1136,880,1227,948 size=700x523
2026-12-03 14:11:25 UTC  CROP  P09 P09_c01.jpg scan_box=801,974,1136,1058 size=700x176
2026-12-03 14:11:25 UTC  CROP  P10 P10_c01.jpg scan_box=1404,945,1492,1026 size=700x644
2026-12-03 14:11:26 UTC  CROP  P12 P12_c01.jpg scan_box=766,1276,863,1347 size=700x512
2026-12-03 14:11:26 UTC  CROP  P13 P13_c01.jpg scan_box=517,1219,870,1292 size=700x145
2026-12-03 14:11:26 UTC  CROP  P13 P13_c02.jpg scan_box=877,1208,1228,1295 size=700x174
2026-12-03 14:11:26 UTC  CROP  P14 P14_c01.jpg scan_box=630,1340,827,1417 size=700x274
2026-12-03 14:11:26 UTC  CROP  P14 P14_c02.jpg scan_box=988,1333,1251,1408 size=700x200
2026-12-03 14:11:26 UTC  CROP  P15 P15_c01.jpg scan_box=1151,1369,1483,1462 size=700x196
2026-12-03 14:11:27 UTC  CROP  P16 P16_c01.jpg scan_box=604,1508,692,1583 size=700x597
2026-12-03 14:11:27 UTC  CROP  P19 P19_c01.jpg scan_box=1151,1648,1347,1760 size=700x400
2026-12-03 14:11:27 UTC  CROP  P20 P20_c01.jpg scan_box=1145,1779,1454,1872 size=700x211
2026-12-03 14:11:27 UTC  CROP  P21 P21_c01.jpg scan_box=388,1931,551,2037 size=700x455
2026-12-03 14:11:27 UTC  CROP  P22 P22_c01.jpg scan_box=901,1906,1008,1995 size=700x582
2026-12-03 14:12:43 UTC  READINGS  places=18 letters=28 seen_sha256=1837fe180572821e19bf44a720aab331bbc63b750c28c21cd1c178faf33b4a23
2026-12-03 14:14:10 UTC  CROP  P13 P13_c03.jpg scan_box=474,1196,960,1370 size=700x251 on=G03
2026-12-03 14:15:05 UTC  CROP  X01 X01_c01.jpg scan_box=472,1226,887,1364 size=700x233 on=G04
2026-12-03 14:16:50 UTC  APPLY  places=18 changed=12 page_sha256=19785d1e52896e403df262a3f6edccc2fcc04aac4358d417d2ddaded7c28460d answers_sha256=1a47081658847ed032bfa66d965d25b6e1abc233e92a5d8a71bd82517f51709c unknown_commands=0
2026-12-03 14:16:50 UTC  DONE  all conditions hold
```
