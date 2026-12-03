# How the run worked: Q157x3_07_157-3_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_07_157-3_034

Page: cote 157-3, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 14 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:19:57 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=26
2026-12-03 18:20:53 UTC  CROP  P02 P02_c01.jpg scan_box=1452,41,1652,135 size=700x329
2026-12-03 18:20:53 UTC  CROP  P03 P03_c01.jpg scan_box=407,139,508,234 size=700x658
2026-12-03 18:20:53 UTC  CROP  P05 P05_c01.jpg scan_box=312,391,447,480 size=700x461
2026-12-03 18:20:53 UTC  CROP  P06 P06_c01.jpg scan_box=792,339,1137,439 size=700x203
2026-12-03 18:20:53 UTC  CROP  P07 P07_c01.jpg scan_box=1295,316,1462,444 size=700x537
2026-12-03 18:20:53 UTC  CROP  P09 P09_c01.jpg scan_box=581,655,758,758 size=700x407
2026-12-03 18:20:54 UTC  CROP  P10 P10_c01.jpg scan_box=1170,594,1551,685 size=700x167
2026-12-03 18:20:54 UTC  CROP  P11 P11_c01.jpg scan_box=1045,693,1408,803 size=700x212
2026-12-03 18:20:54 UTC  CROP  P12 P12_c01.jpg scan_box=280,868,462,979 size=700x427
2026-12-03 18:20:54 UTC  CROP  P13 P13_c01.jpg scan_box=850,788,1244,924 size=700x242
2026-12-03 18:20:54 UTC  CROP  P15 P15_c01.jpg scan_box=712,964,839,1065 size=700x557
2026-12-03 18:20:54 UTC  CROP  P18 P18_c01.jpg scan_box=458,1394,976,1515 size=700x164
2026-12-03 18:20:55 UTC  CROP  P21 P21_c01.jpg scan_box=891,1599,1483,1743 size=700x170
2026-12-03 18:20:55 UTC  CROP  P22 P22_c01.jpg scan_box=868,1738,1218,1836 size=700x196
2026-12-03 18:20:55 UTC  CROP  P26 P26_c01.jpg scan_box=1021,2286,1337,2357 size=700x157
2026-12-03 18:20:55 UTC  CROP  P27 P27_c01.jpg scan_box=37,1503,252,1785 size=534x700 on=G03
2026-12-03 18:22:29 UTC  READINGS  places=16 letters=16 seen_sha256=8f2c7716d049d9d6a60a9f7be40126ebb57b949724c9fb5d939cf343e2e9df38
2026-12-03 18:23:32 UTC  CROP  P05 P05_c02.jpg scan_box=486,366,610,491 size=694x700
2026-12-03 18:23:32 UTC  CROP  P10 P10_c02.jpg scan_box=1428,592,1556,671 size=700x432
2026-12-03 18:24:44 UTC  APPLY  places=16 changed=15 page_sha256=709c34a0c8949d1cc6f1a3a4a4ddf7a7cdd73faedffd2d802f5fae843ddd2796 answers_sha256=dcaaf5bf53da97fa9f241430b051fe1819c9c7223cba1de9837ef8a12f66fae9 unknown_commands=0
2026-12-03 18:24:44 UTC  DONE  all conditions hold
```
