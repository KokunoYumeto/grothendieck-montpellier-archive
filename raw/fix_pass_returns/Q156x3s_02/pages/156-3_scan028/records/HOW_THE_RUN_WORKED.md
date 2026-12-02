# How the run worked: Q156x3s_02_156-3_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_02_156-3_028

Page: cote 156-3, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 16:05:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:58:47 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=23
2026-12-02 15:59:59 UTC  CROP  P05 P05_c01.jpg scan_box=930,534,1421,651 size=700x167
2026-12-02 15:59:59 UTC  CROP  P06 P06_c01.jpg scan_box=588,695,939,803 size=700x215
2026-12-02 15:59:59 UTC  CROP  P07 P07_c01.jpg scan_box=1136,779,1639,891 size=700x156
2026-12-02 16:00:00 UTC  CROP  P08 P08_c01.jpg scan_box=1195,877,1420,976 size=700x308
2026-12-02 16:00:00 UTC  CROP  P09 P09_c01.jpg scan_box=387,1004,637,1106 size=700x286
2026-12-02 16:00:00 UTC  CROP  P12 P12_c01.jpg scan_box=757,1325,975,1448 size=700x395
2026-12-02 16:00:00 UTC  CROP  P15 P15_c01.jpg scan_box=223,1469,551,1569 size=700x213
2026-12-02 16:00:00 UTC  CROP  P17 P17_c01.jpg scan_box=690,1523,947,1675 size=700x414
2026-12-02 16:00:01 UTC  CROP  P19 P19_c01.jpg scan_box=1293,1493,1529,1599 size=700x314
2026-12-02 16:00:01 UTC  CROP  P22 P22_c01.jpg scan_box=857,1922,1330,2068 size=700x216
2026-12-02 16:00:01 UTC  CROP  P23 P23_c01.jpg scan_box=1188,2225,1629,2324 size=700x157
2026-12-02 16:00:01 UTC  CROP  P23 P23_c02.jpg scan_box=1303,2241,1403,2309 size=700x476
2026-12-02 16:00:01 UTC  CROP  P24 P24_c01.jpg scan_box=1429,670,1660,1101 size=375x700 on=G02
2026-12-02 16:00:02 UTC  CROP  X01 X01_c01.jpg scan_box=642,1135,951,1226 size=700x206 on=G03
2026-12-02 16:00:02 UTC  CROP  X02 X02_c01.jpg scan_box=543,1450,838,1555 size=700x249 on=G03
2026-12-02 16:01:15 UTC  READINGS  places=12 letters=13 seen_sha256=fb5b72e7870abe4c67339bd0557c568fd9a59bae12429b02eb875b8cb4bdcdc3
2026-12-02 16:05:41 UTC  APPLY  places=12 changed=8 page_sha256=5a862a72114212232364b6965d049a937a22a92fdcb29304108ab874e335f9b8 answers_sha256=185f9ddde9011d0b9de73ab3847d4c62db138af5047085127950988589565b80 unknown_commands=0
2026-12-02 16:05:41 UTC  DONE  all conditions hold
```
