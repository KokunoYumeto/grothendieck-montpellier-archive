# How the run worked: Q157x5_07_157-5_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_07_157-5_037

Page: cote 157-5, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:04 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=39
2026-12-03 15:39:41 UTC  CROP  P01 P01_c01.jpg scan_box=812,46,1484,179 size=700x139
2026-12-03 15:39:42 UTC  CROP  P05 P05_c01.jpg scan_box=575,297,752,393 size=700x380
2026-12-03 15:39:42 UTC  CROP  P07 P07_c01.jpg scan_box=467,373,653,468 size=700x358
2026-12-03 15:39:43 UTC  CROP  P10 P10_c01.jpg scan_box=1056,426,1267,505 size=700x262
2026-12-03 15:39:44 UTC  CROP  P11 P11_c01.jpg scan_box=625,548,1131,647 size=700x137
2026-12-03 15:39:44 UTC  CROP  P13 P13_c01.jpg scan_box=436,669,591,749 size=700x361
2026-12-03 15:39:45 UTC  CROP  P14 P14_c01.jpg scan_box=589,642,780,744 size=700x374
2026-12-03 15:39:46 UTC  CROP  P15 P15_c01.jpg scan_box=1385,579,1656,682 size=700x266
2026-12-03 15:39:46 UTC  CROP  P16 P16_c01.jpg scan_box=962,696,1185,799 size=700x323
2026-12-03 15:39:47 UTC  CROP  P17 P17_c01.jpg scan_box=1357,671,1633,774 size=700x261
2026-12-03 15:39:48 UTC  CROP  P18 P18_c01.jpg scan_box=861,787,1394,939 size=700x200
2026-12-03 15:39:48 UTC  CROP  P22 P22_c01.jpg scan_box=309,1220,493,1324 size=700x396
2026-12-03 15:39:49 UTC  CROP  P24 P24_c01.jpg scan_box=321,1332,516,1437 size=700x377
2026-12-03 15:39:50 UTC  CROP  P25 P25_c01.jpg scan_box=720,1300,849,1402 size=700x553
2026-12-03 15:39:50 UTC  CROP  P30 P30_c01.jpg scan_box=1189,1396,1644,1544 size=700x228
2026-12-03 15:39:51 UTC  CROP  P31 P31_c01.jpg scan_box=323,1673,574,1765 size=700x257
2026-12-03 15:39:52 UTC  CROP  P32 P32_c01.jpg scan_box=509,1821,689,1913 size=700x358
2026-12-03 15:39:52 UTC  CROP  P34 P34_c01.jpg scan_box=752,1954,926,2059 size=700x422
2026-12-03 15:39:53 UTC  CROP  P38 P38_c01.jpg scan_box=1318,2101,1659,2196 size=700x195
2026-12-03 15:39:54 UTC  CROP  P39 P39_c01.jpg scan_box=702,2229,949,2317 size=700x249
2026-12-03 15:41:59 UTC  CROP  P18 P18_c02.jpg scan_box=1208,822,1298,941 size=529x700
2026-12-03 15:42:00 UTC  CROP  P37 P37_c01.jpg scan_box=293,2170,476,2279 size=700x417 on=G04
2026-12-03 15:42:48 UTC  READINGS  places=20 letters=20 seen_sha256=a1a7765acfa9c8025b2598e84d8be80a18fff6ab7084a670725119e48aeb4eb3
2026-12-03 15:44:30 UTC  CROP  X01 X01_c01.jpg scan_box=1251,2017,1452,2104 size=700x303 on=G04
2026-12-03 15:45:21 UTC  CROP  X02 X02_c01.jpg scan_box=969,173,1057,258 size=700x676 on=G01
2026-12-03 15:47:02 UTC  APPLY  places=20 changed=19 page_sha256=0cbefac6fee2ab72531169903556cb11dc9cd9337014b7ead8579899c14f4a49 answers_sha256=4bf4d24a217aba3b2f14092133cdd35e41f1779bbc4ea45d08b391478d22524d unknown_commands=0
2026-12-03 15:47:03 UTC  DONE  all conditions hold
2026-12-03 15:58:54 UTC  DONE  all conditions hold
```
