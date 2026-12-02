# How the run worked: Q9_22_9_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_22_9_028

Page: cote 9, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 13:20:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:54:03 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=17
2026-12-02 12:56:03 UTC  CROP  P01 P01_c01.jpg scan_box=479,59,647,182 size=700x512
2026-12-02 12:56:04 UTC  CROP  P01 P01_c02.jpg scan_box=724,55,1051,180 size=700x268
2026-12-02 12:56:04 UTC  CROP  P05 P05_c01.jpg scan_box=229,470,708,571 size=700x148
2026-12-02 12:56:04 UTC  CROP  P06 P06_c01.jpg scan_box=624,551,972,674 size=700x247
2026-12-02 12:56:05 UTC  CROP  P06 P06_c02.jpg scan_box=1042,543,1360,655 size=700x247
2026-12-02 12:56:05 UTC  CROP  P06 P06_c03.jpg scan_box=1037,650,1357,782 size=700x289
2026-12-02 12:56:05 UTC  CROP  P07 P07_c01.jpg scan_box=830,1014,962,1153 size=665x700
2026-12-02 12:56:06 UTC  CROP  P07 P07_c02.jpg scan_box=1104,1001,1347,1110 size=700x314
2026-12-02 12:56:06 UTC  CROP  P08 P08_c01.jpg scan_box=480,1229,820,1323 size=700x194
2026-12-02 12:56:07 UTC  CROP  P10 P10_c01.jpg scan_box=239,1469,543,1553 size=700x193
2026-12-02 12:56:07 UTC  CROP  P11 P11_c01.jpg scan_box=995,1412,1089,1498 size=700x640
2026-12-02 12:56:07 UTC  CROP  P11 P11_c02.jpg scan_box=1469,1371,1648,1469 size=700x383
2026-12-02 12:56:08 UTC  CROP  P12 P12_c01.jpg scan_box=1042,1503,1251,1590 size=700x291
2026-12-02 12:56:08 UTC  CROP  P14 P14_c01.jpg scan_box=364,1670,487,1757 size=700x495
2026-12-02 12:56:08 UTC  CROP  P15 P15_c01.jpg scan_box=1401,1570,1594,1669 size=700x359
2026-12-02 12:56:08 UTC  CROP  P15 P15_c02.jpg scan_box=1359,1674,1627,1773 size=700x259
2026-12-02 12:56:09 UTC  CROP  P16 P16_c01.jpg scan_box=665,1787,891,1911 size=700x384
2026-12-02 12:56:09 UTC  CROP  P16 P16_c02.jpg scan_box=1100,1771,1649,1898 size=700x162
2026-12-02 12:58:00 UTC  CROP  P05 P05_c02.jpg scan_box=231,493,350,569 size=700x447
2026-12-02 12:58:48 UTC  READINGS  places=11 letters=22 seen_sha256=0805228e5a2af301ef9cb9ffb4cee110684ab284715b6092a7ee2af8104faf4a
2026-12-02 13:03:34 UTC  APPLY  places=11 changed=5 page_sha256=9e460eae916baded01ae981a39422b4b6990e5cac141cf29262e1bef2399eb0e answers_sha256=c89a05d80570d048f939773085abb816e651fc4a7ea471e110068e1b3a52ba1b unknown_commands=0
2026-12-02 13:03:34 UTC  DONE  all conditions hold
2026-12-02 13:20:28 UTC  DONE  all conditions hold
```
