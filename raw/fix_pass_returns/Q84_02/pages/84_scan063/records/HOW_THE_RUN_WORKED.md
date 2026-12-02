# How the run worked: Q84_02_84_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_02_84_063

Page: cote 84, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:20 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=23
2026-12-02 12:35:16 UTC  CROP  P01 P01_c01.jpg scan_box=1052,44,1313,196 size=700x408
2026-12-02 12:35:16 UTC  CROP  P02 P02_c01.jpg scan_box=184,131,237,202 size=523x700
2026-12-02 12:35:16 UTC  CROP  P03 P03_c01.jpg scan_box=437,211,531,266 size=700x410
2026-12-02 12:35:16 UTC  CROP  P04 P04_c01.jpg scan_box=1205,198,1319,245 size=700x289
2026-12-02 12:35:17 UTC  CROP  P05 P05_c01.jpg scan_box=338,400,468,448 size=700x258
2026-12-02 12:35:17 UTC  CROP  P07 P07_c01.jpg scan_box=402,671,503,825 size=459x700
2026-12-02 12:35:17 UTC  CROP  P07 P07_c02.jpg scan_box=488,1099,746,1188 size=700x241
2026-12-02 12:35:17 UTC  CROP  P09 P09_c01.jpg scan_box=256,1367,333,1466 size=544x700
2026-12-02 12:35:17 UTC  CROP  P16 P16_c01.jpg scan_box=532,1719,1044,1808 size=700x122
2026-12-02 12:35:18 UTC  CROP  P17 P17_c01.jpg scan_box=1175,1685,1540,1869 size=700x353
2026-12-02 12:35:18 UTC  CROP  P17 P17_c02.jpg scan_box=1235,1861,1659,1940 size=700x130
2026-12-02 12:35:18 UTC  CROP  P18 P18_c01.jpg scan_box=446,1976,621,2052 size=700x304
2026-12-02 12:35:18 UTC  CROP  P19 P19_c01.jpg scan_box=654,1985,881,2035 size=700x154
2026-12-02 12:35:18 UTC  CROP  P21 P21_c01.jpg scan_box=799,2016,1267,2103 size=700x130
2026-12-02 12:35:19 UTC  CROP  P23 P23_c01.jpg scan_box=307,2249,535,2348 size=700x304
2026-12-02 12:35:19 UTC  CROP  P23 P23_c02.jpg scan_box=714,2210,994,2339 size=700x322
2026-12-02 12:35:19 UTC  CROP  P23 P23_c03.jpg scan_box=1286,2220,1544,2340 size=700x326
2026-12-02 12:36:28 UTC  CROP  P21 P21_c02.jpg scan_box=780,1984,899,2056 size=700x424
2026-12-02 12:37:01 UTC  READINGS  places=13 letters=26 seen_sha256=f0947e9e78c095517daedb6fc6764a1fed2e7026e03d4e4755e2e7e4a004f8b8
2026-12-02 12:40:02 UTC  APPLY  places=13 changed=6 page_sha256=7c0bdc521020447c3d0503b23a4eb9e2a07087471bf9100fdb23f1da993cdd0b answers_sha256=ee0b43caf0ae21d700c3287484d5478d03e4c7bd7fc41a64e18412a479b339a9 unknown_commands=1
2026-12-02 12:40:02 UTC  DONE  all conditions hold
2026-12-02 13:05:23 UTC  DONE  all conditions hold
2026-12-02 13:06:12 UTC  DONE  all conditions hold
2026-12-02 13:12:42 UTC  DONE  all conditions hold
```
