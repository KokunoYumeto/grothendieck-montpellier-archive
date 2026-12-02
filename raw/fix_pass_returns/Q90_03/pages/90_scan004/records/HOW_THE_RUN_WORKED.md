# How the run worked: Q90_03_90_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_03_90_004

Page: cote 90, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:52 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-02 12:21:59 UTC  CROP  P01 P01_c01.jpg scan_box=603,84,706,182 size=700x666
2026-12-02 12:21:59 UTC  CROP  P02 P02_c01.jpg scan_box=1273,180,1393,250 size=700x408
2026-12-02 12:21:59 UTC  CROP  P03 P03_c01.jpg scan_box=902,282,1001,363 size=700x573
2026-12-02 12:21:59 UTC  CROP  P04 P04_c01.jpg scan_box=321,588,496,679 size=700x364
2026-12-02 12:22:00 UTC  CROP  P05 P05_c01.jpg scan_box=647,590,907,663 size=700x197
2026-12-02 12:22:00 UTC  CROP  P06 P06_c01.jpg scan_box=1383,550,1652,653 size=700x268
2026-12-02 12:22:00 UTC  CROP  P07 P07_c01.jpg scan_box=1123,802,1325,875 size=700x253
2026-12-02 12:22:00 UTC  CROP  P09 P09_c01.jpg scan_box=1186,900,1564,992 size=700x170
2026-12-02 12:22:00 UTC  CROP  P10 P10_c01.jpg scan_box=912,1134,1026,1199 size=700x399
2026-12-02 12:22:01 UTC  CROP  P11 P11_c01.jpg scan_box=654,1308,1563,1409 size=700x78
2026-12-02 12:22:01 UTC  CROP  P13 P13_c01.jpg scan_box=307,1642,517,1731 size=700x297
2026-12-02 12:22:01 UTC  CROP  P14 P14_c01.jpg scan_box=993,1771,1068,1847 size=691x700
2026-12-02 12:22:01 UTC  CROP  P15 P15_c01.jpg scan_box=560,1860,708,1946 size=700x407
2026-12-02 12:22:01 UTC  CROP  P16 P16_c01.jpg scan_box=1198,1865,1441,1937 size=700x207
2026-12-02 12:22:02 UTC  CROP  P17 P17_c01.jpg scan_box=1477,1854,1619,1922 size=700x335
2026-12-02 12:22:02 UTC  CROP  P18 P18_c01.jpg scan_box=816,1986,1046,2040 size=700x164
2026-12-02 12:22:02 UTC  CROP  P19 P19_c01.jpg scan_box=1311,1912,1662,1982 size=700x140
2026-12-02 12:22:02 UTC  CROP  P20 P20_c01.jpg scan_box=508,2054,835,2122 size=700x146
2026-12-02 12:22:53 UTC  READINGS  places=19 letters=38 seen_sha256=7f51e6491e91727287727a6870e7d20c9d75adbc8f1cc11cbc27fbc261feb5fe
2026-12-02 12:24:21 UTC  CROP  P22 P22_c01.jpg scan_box=1428,1914,1673,2059 size=700x414
2026-12-02 12:25:35 UTC  APPLY  places=19 changed=3 page_sha256=a2eee7a9b4ba865e9941598dd638f82dd1aa4c8bb4d08359601692d6a28fe21f answers_sha256=93823ca504471d631506b86446dad657188fa725edd1fb8baa741ab13d59941c unknown_commands=0
2026-12-02 12:25:35 UTC  DONE  all conditions hold
2026-12-02 12:57:55 UTC  DONE  all conditions hold
```
