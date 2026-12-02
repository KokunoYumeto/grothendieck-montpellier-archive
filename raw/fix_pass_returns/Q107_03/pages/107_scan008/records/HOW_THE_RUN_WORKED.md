# How the run worked: Q107_03_107_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_03_107_008

Page: cote 107, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 19:56:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:49:12 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=26
2026-12-02 19:50:56 UTC  CROP  P01 P01_c01.jpg scan_box=595,173,826,307 size=700x406
2026-12-02 19:50:57 UTC  CROP  P02 P02_c01.jpg scan_box=1426,222,1853,313 size=700x149
2026-12-02 19:50:57 UTC  CROP  P05 P05_c01.jpg scan_box=1402,318,1786,444 size=700x230
2026-12-02 19:50:58 UTC  CROP  P06 P06_c01.jpg scan_box=260,449,511,583 size=700x374
2026-12-02 19:50:58 UTC  CROP  P07 P07_c01.jpg scan_box=521,447,907,567 size=700x218
2026-12-02 19:50:59 UTC  CROP  P09 P09_c01.jpg scan_box=1638,544,1932,686 size=700x338 on=G01
2026-12-02 19:50:59 UTC  CROP  P10 P10_c01.jpg scan_box=844,935,990,1062 size=700x609 on=G02
2026-12-02 19:51:00 UTC  CROP  P11 P11_c01.jpg scan_box=241,1313,337,1410 size=693x700
2026-12-02 19:51:01 UTC  CROP  P12 P12_c01.jpg scan_box=358,1392,507,1464 size=700x338
2026-12-02 19:51:01 UTC  CROP  P13 P13_c01.jpg scan_box=574,1383,1024,1460 size=700x120
2026-12-02 19:51:02 UTC  CROP  P14 P14_c01.jpg scan_box=241,1441,893,1543 size=700x110 on=G03
2026-12-02 19:51:03 UTC  CROP  P16 P16_c01.jpg scan_box=932,1506,1055,1607 size=700x575 on=G03
2026-12-02 19:51:03 UTC  CROP  P18 P18_c01.jpg scan_box=1456,1650,2066,1762 size=700x129
2026-12-02 19:51:04 UTC  CROP  P20 P20_c01.jpg scan_box=1055,1973,1767,2085 size=700x110 on=G04
2026-12-02 19:51:04 UTC  CROP  P23 P23_c01.jpg scan_box=1397,2117,1556,2232 size=700x506
2026-12-02 19:51:05 UTC  CROP  P24 P24_c01.jpg scan_box=939,2177,1413,2291 size=700x168
2026-12-02 19:51:05 UTC  CROP  P25 P25_c01.jpg scan_box=379,2333,1086,2429 size=700x95
2026-12-02 19:51:06 UTC  CROP  P26 P26_c01.jpg scan_box=1062,2637,1742,2748 size=700x114
2026-12-02 19:51:07 UTC  CROP  P26 P26_c02.jpg scan_box=1301,2407,1941,2550 size=700x156
2026-12-02 19:51:07 UTC  CROP  P27 P27_c01.jpg scan_box=1436,1752,2208,1948 size=700x178 on=G04
2026-12-02 19:51:07 UTC  CROP  P29 P29_c01.jpg scan_box=154,2789,772,2943 size=700x174 on=G05
2026-12-02 19:51:09 UTC  CROP  P29 P29_c02.jpg scan_box=730,2786,1328,2954 size=700x197 on=G05
2026-12-02 19:51:09 UTC  CROP  P29 P29_c03.jpg scan_box=1287,2791,1820,2959 size=700x221 on=G05
2026-12-02 19:51:10 UTC  CROP  P29 P29_c04.jpg scan_box=1689,2784,2210,2971 size=700x251 on=G05
2026-12-02 19:51:11 UTC  CROP  P29 P29_c05.jpg scan_box=1037,2938,1700,3010 size=700x76 on=G05
2026-12-02 19:53:01 UTC  READINGS  places=22 letters=41 seen_sha256=4842a11a9f2c7ff9c5dbec38bb55a97f9f6111d521fe0d980e68f7fc4abb7a57
2026-12-02 19:54:32 UTC  CROP  P29 P29_c06.jpg scan_box=1430,2898,1907,2964 size=700x97 on=G05
2026-12-02 19:56:38 UTC  APPLY  places=22 changed=7 page_sha256=cd48801c93aaa6db9296688657ed8faa3fc8930b0a26c69f50e64717a5dff8ab answers_sha256=0f2f7a85ecf19c9a0632b98921d47c294ca5fde3521a05965cb4f83e55adfe45 unknown_commands=0
2026-12-02 19:56:39 UTC  DONE  all conditions hold
```
