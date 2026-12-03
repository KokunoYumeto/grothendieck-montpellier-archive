# How the run worked: Q157x4_55_157-4_276

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_55_157-4_276

Page: cote 157-4, scan 276. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:50 UTC  PLACES  places=17 pictures=2 his=0 placed_by_map=28
2026-12-03 15:46:22 UTC  CROP  P01 P01_c01.jpg scan_box=517,119,944,395 size=700x452
2026-12-03 15:46:22 UTC  CROP  P02 P02_c01.jpg scan_box=697,436,803,495 size=700x390
2026-12-03 15:46:23 UTC  CROP  P07 P07_c01.jpg scan_box=1468,446,1604,544 size=700x504
2026-12-03 15:46:23 UTC  CROP  P10 P10_c01.jpg scan_box=648,890,785,971 size=700x414 on=G01
2026-12-03 15:46:24 UTC  CROP  P10 P10_c02.jpg scan_box=1250,794,1526,906 size=700x284 on=G01
2026-12-03 15:46:24 UTC  CROP  P11 P11_c01.jpg scan_box=270,1022,401,1115 size=700x497
2026-12-03 15:46:24 UTC  CROP  P13 P13_c01.jpg scan_box=285,1127,409,1210 size=700x469
2026-12-03 15:46:25 UTC  CROP  P14 P14_c01.jpg scan_box=949,1201,1166,1292 size=700x294
2026-12-03 15:46:25 UTC  CROP  P16 P16_c01.jpg scan_box=279,1459,575,1571 size=700x265
2026-12-03 15:46:25 UTC  CROP  P17 P17_c01.jpg scan_box=819,1558,1048,1670 size=700x342
2026-12-03 15:46:26 UTC  CROP  P18 P18_c01.jpg scan_box=573,1665,909,1848 size=700x381
2026-12-03 15:46:26 UTC  CROP  P19 P19_c01.jpg scan_box=495,1655,1136,1813 size=700x173
2026-12-03 15:46:26 UTC  CROP  P20 P20_c01.jpg scan_box=283,1783,773,1945 size=700x231
2026-12-03 15:46:26 UTC  CROP  P21 P21_c01.jpg scan_box=858,1737,1071,1844 size=700x352
2026-12-03 15:46:27 UTC  CROP  P22 P22_c01.jpg scan_box=1024,1680,1512,1823 size=700x205
2026-12-03 15:46:27 UTC  CROP  P23 P23_c01.jpg scan_box=1150,1642,1661,1802 size=700x219
2026-12-03 15:46:28 UTC  CROP  P24 P24_c01.jpg scan_box=260,2029,489,2162 size=700x407
2026-12-03 15:46:28 UTC  CROP  P25 P25_c01.jpg scan_box=1323,1911,1483,2017 size=700x464
2026-12-03 15:48:15 UTC  READINGS  places=17 letters=17 seen_sha256=3679aee5ed8e4c82b551d4ff954bfaa773e77257e37b1829b7d27d2de83a18f7
2026-12-03 15:49:35 UTC  CROP  P17 P17_c02.jpg scan_box=930,1562,1077,1653 size=700x433
2026-12-03 15:49:36 UTC  CROP  P19 P19_c02.jpg scan_box=827,1638,1168,1760 size=700x250
2026-12-03 15:49:36 UTC  CROP  P22 P22_c02.jpg scan_box=1281,1646,1663,1785 size=700x255
2026-12-03 15:51:41 UTC  APPLY  places=17 changed=13 page_sha256=eabf9432e6ea57672f834dd16f621fbcb4e160fd94ae4cf91408a6cd23643993 answers_sha256=0fcfdec8dfc4e10283cfa7a4afe7546c380e69c5f393ecb8044a18d017a309b4 unknown_commands=0
2026-12-03 15:51:41 UTC  DONE  all conditions hold
```
