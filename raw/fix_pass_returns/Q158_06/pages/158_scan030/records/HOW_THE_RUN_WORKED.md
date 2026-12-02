# How the run worked: Q158_06_158_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_06_158_030

Page: cote 158, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 12:35:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:10 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=17
2026-12-02 12:00:00 UTC  CROP  P01 P01_c01.jpg scan_box=880,200,1170,317 size=700x282
2026-12-02 12:00:00 UTC  CROP  P01 P01_c02.jpg scan_box=1363,200,1662,333 size=700x311
2026-12-02 12:00:00 UTC  CROP  P02 P02_c01.jpg scan_box=264,391,392,482 size=700x498
2026-12-02 12:00:01 UTC  CROP  P03 P03_c01.jpg scan_box=882,478,1183,602 size=700x288
2026-12-02 12:00:01 UTC  CROP  P04 P04_c01.jpg scan_box=585,630,641,697 size=585x700
2026-12-02 12:00:01 UTC  CROP  P05 P05_c01.jpg scan_box=903,663,1210,774 size=700x253
2026-12-02 12:00:01 UTC  CROP  P06 P06_c01.jpg scan_box=458,843,520,908 size=668x700
2026-12-02 12:00:01 UTC  CROP  P08 P08_c01.jpg scan_box=1433,992,1547,1069 size=700x473 on=G02
2026-12-02 12:00:02 UTC  CROP  P09 P09_c01.jpg scan_box=747,1229,1107,1357 size=700x249
2026-12-02 12:00:02 UTC  CROP  P10 P10_c01.jpg scan_box=304,1438,388,1505 size=700x558
2026-12-02 12:00:02 UTC  CROP  P11 P11_c01.jpg scan_box=543,1513,642,1588 size=700x530
2026-12-02 12:00:02 UTC  CROP  P12 P12_c01.jpg scan_box=1257,1424,1465,1509 size=700x286
2026-12-02 12:00:02 UTC  CROP  P13 P13_c01.jpg scan_box=973,1545,1443,1673 size=700x191
2026-12-02 12:00:03 UTC  CROP  P14 P14_c01.jpg scan_box=526,1689,745,1938 size=616x700
2026-12-02 12:00:03 UTC  CROP  P14 P14_c02.jpg scan_box=753,1675,1077,1916 size=700x521
2026-12-02 12:00:03 UTC  CROP  P15 P15_c01.jpg scan_box=966,1902,1127,1986 size=700x365
2026-12-02 12:00:03 UTC  CROP  P17 P17_c01.jpg scan_box=281,2187,341,2258 size=592x700
2026-12-02 12:00:03 UTC  CROP  P18 P18_c01.jpg scan_box=31,231,315,419 size=700x463
2026-12-02 12:01:34 UTC  READINGS  places=16 letters=31 seen_sha256=f7046b7a175e66b839538bc43b99b785f20be81e98b8ab87f8b12d89033e3882
2026-12-02 12:03:22 UTC  CROP  P08 P08_c02.jpg scan_box=183,1124,503,1264 size=700x306 on=page.jpg
2026-12-02 12:03:22 UTC  CROP  P18 P18_c02.jpg scan_box=211,235,303,339 size=619x700
2026-12-02 12:05:19 UTC  APPLY  places=16 changed=8 page_sha256=acb9eb0ee23ce99a3309385583d81f9c44ed80cefb2e5e1890adb28c870a00de answers_sha256=1f65825df341b1772a8f8ce6b70e414b85cc59ae60930f397d4b408624cc1367 unknown_commands=0
2026-12-02 12:05:19 UTC  DONE  all conditions hold
2026-12-02 12:34:37 UTC  APPLY  places=16 changed=8 page_sha256=acb9eb0ee23ce99a3309385583d81f9c44ed80cefb2e5e1890adb28c870a00de answers_sha256=6ef27c8c1ffaa1fa69ac2b84c192b7168045716ee82415365ac249163784fb57 unknown_commands=0
2026-12-02 12:34:37 UTC  DONE  all conditions hold
2026-12-02 12:35:08 UTC  DONE  all conditions hold
```
