# How the run worked: Q85_10_85_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_10_85_053

Page: cote 85, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:11 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=26
2026-12-02 11:46:25 UTC  CROP  P01 P01_c01.jpg scan_box=293,29,483,132 size=700x379
2026-12-02 11:46:25 UTC  CROP  P01 P01_c02.jpg scan_box=938,171,1263,267 size=700x207
2026-12-02 11:46:25 UTC  CROP  P03 P03_c01.jpg scan_box=723,337,931,417 size=700x269
2026-12-02 11:46:26 UTC  CROP  P04 P04_c01.jpg scan_box=1048,418,1553,530 size=700x155
2026-12-02 11:46:26 UTC  CROP  P05 P05_c01.jpg scan_box=586,509,860,599 size=700x230
2026-12-02 11:46:26 UTC  CROP  P06 P06_c01.jpg scan_box=351,716,856,815 size=700x137
2026-12-02 11:46:26 UTC  CROP  P08 P08_c01.jpg scan_box=549,929,965,1023 size=700x158
2026-12-02 11:46:26 UTC  CROP  P09 P09_c01.jpg scan_box=673,1036,1091,1304 size=700x449
2026-12-02 11:46:26 UTC  CROP  P10 P10_c01.jpg scan_box=631,1230,856,1341 size=700x345
2026-12-02 11:46:27 UTC  CROP  P12 P12_c01.jpg scan_box=540,1499,831,1571 size=700x173
2026-12-02 11:46:27 UTC  CROP  P13 P13_c01.jpg scan_box=557,1547,655,1610 size=700x450
2026-12-02 11:46:27 UTC  CROP  P14 P14_c01.jpg scan_box=824,1541,916,1603 size=700x472
2026-12-02 11:46:27 UTC  CROP  P15 P15_c01.jpg scan_box=745,1599,1109,1683 size=700x162
2026-12-02 11:46:27 UTC  CROP  P17 P17_c01.jpg scan_box=1359,1675,1653,1800 size=700x298
2026-12-02 11:46:28 UTC  CROP  P19 P19_c01.jpg scan_box=712,1834,809,1903 size=700x498
2026-12-02 11:46:28 UTC  CROP  P24 P24_c01.jpg scan_box=697,2102,789,2175 size=700x555
2026-12-02 11:46:28 UTC  CROP  P25 P25_c01.jpg scan_box=915,2209,1100,2279 size=700x265
2026-12-02 11:46:28 UTC  CROP  P27 P27_c01.jpg scan_box=24,2004,367,2180 size=700x359 on=G05
2026-12-02 11:46:28 UTC  CROP  P27 P27_c02.jpg scan_box=39,2104,387,2275 size=700x344 on=G05
2026-12-02 11:47:51 UTC  READINGS  places=17 letters=31 seen_sha256=11b07e013b8431fd80e305c29469e865850d24af029f1caed3f3ad730f482789
2026-12-02 11:49:22 UTC  CROP  P08 P08_c02.jpg scan_box=606,947,679,1014 size=700x642
2026-12-02 11:49:23 UTC  CROP  P19 P19_c02.jpg scan_box=866,1826,1626,1931 size=700x97
2026-12-02 11:50:53 UTC  APPLY  places=17 changed=8 page_sha256=5068811f2344c6243443c2966242abbb73fee1c09d67aacb3b7ba3ac52b7d366 answers_sha256=52bb1b35128fb6537c8debc9b7d2605430eec80d1a6dda784145547d08f7412a unknown_commands=0
2026-12-02 11:50:53 UTC  DONE  all conditions hold
2026-12-02 12:12:27 UTC  DONE  all conditions hold
```
