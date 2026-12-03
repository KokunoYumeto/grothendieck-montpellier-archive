# How the run worked: Q84_09_84_170

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_09_84_170

Page: cote 84, scan 170. Written by tools/done.py from out/progress.log, 2026-12-03 09:06:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:45:32 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=18
2026-12-03 08:46:46 UTC  CROP  P01 P01_c01.jpg scan_box=532,15,883,155 size=700x279
2026-12-03 08:46:46 UTC  CROP  P01 P01_c02.jpg scan_box=510,195,917,350 size=700x267
2026-12-03 08:46:46 UTC  CROP  P02 P02_c01.jpg scan_box=755,359,899,432 size=700x355
2026-12-03 08:46:46 UTC  CROP  P03 P03_c01.jpg scan_box=984,318,1178,398 size=700x289
2026-12-03 08:46:46 UTC  CROP  P04 P04_c01.jpg scan_box=276,476,547,553 size=700x199
2026-12-03 08:46:47 UTC  CROP  P05 P05_c01.jpg scan_box=598,470,899,554 size=700x195
2026-12-03 08:46:47 UTC  CROP  P06 P06_c01.jpg scan_box=928,442,993,531 size=511x700
2026-12-03 08:46:47 UTC  CROP  P07 P07_c01.jpg scan_box=998,433,1247,532 size=700x278
2026-12-03 08:46:47 UTC  CROP  P10 P10_c01.jpg scan_box=186,689,254,751 size=700x638
2026-12-03 08:46:47 UTC  CROP  P11 P11_c01.jpg scan_box=428,655,694,753 size=700x258
2026-12-03 08:46:47 UTC  CROP  P12 P12_c01.jpg scan_box=895,647,1296,733 size=700x150
2026-12-03 08:46:47 UTC  CROP  P14 P14_c01.jpg scan_box=477,770,591,833 size=700x387
2026-12-03 08:46:48 UTC  CROP  P16 P16_c01.jpg scan_box=21,795,364,991 size=700x400
2026-12-03 08:46:48 UTC  CROP  P16 P16_c02.jpg scan_box=415,846,673,943 size=700x263
2026-12-03 08:46:48 UTC  CROP  P17 P17_c01.jpg scan_box=239,1087,501,1197 size=700x294
2026-12-03 08:46:48 UTC  CROP  P18 P18_c01.jpg scan_box=843,1334,1107,1464 size=700x345
2026-12-03 08:46:48 UTC  CROP  P19 P19_c01.jpg scan_box=1155,72,1671,163 size=700x123 on=G01
2026-12-03 08:46:48 UTC  CROP  P20 P20_c01.jpg scan_box=1144,230,1676,336 size=700x139 on=G02
2026-12-03 08:46:48 UTC  CROP  P21 P21_c01.jpg scan_box=1189,330,1573,475 size=700x264 on=G02
2026-12-03 08:46:49 UTC  CROP  P21 P21_c02.jpg scan_box=1270,479,1673,672 size=700x335 on=G02
2026-12-03 08:48:37 UTC  READINGS  places=17 letters=27 seen_sha256=b881f44079a3b580b88fbb44dd18f684f1d1e9c3c30780a1ffb3b5d3ff765900
2026-12-03 08:49:36 UTC  CROP  P19 P19_c02.jpg scan_box=1160,83,1287,155 size=700x397 on=G01
2026-12-03 08:49:37 UTC  CROP  P17 P17_c02.jpg scan_box=26,1017,173,1083 size=700x314
2026-12-03 08:51:21 UTC  APPLY  places=17 changed=14 page_sha256=465a75c437cd965bd3c04ce5327161ec92bc90bc685171946fe25062e8f90763 answers_sha256=4b5123661286173c486da9383271a76bc7cfcdb8c2591d148ee138ca62bf5514 unknown_commands=0
2026-12-03 08:51:21 UTC  DONE  all conditions hold
2026-12-03 09:06:06 UTC  DONE  all conditions hold
```
