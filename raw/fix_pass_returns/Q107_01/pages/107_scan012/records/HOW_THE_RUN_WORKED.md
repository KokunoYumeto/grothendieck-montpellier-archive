# How the run worked: Q107_01_107_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_01_107_012

Page: cote 107, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:29:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:14 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=9
2026-12-02 11:33:50 UTC  CROP  P01 P01_c01.jpg scan_box=2595,235,2950,350 size=700x227
2026-12-02 11:33:50 UTC  CROP  P02 P02_c01.jpg scan_box=1804,141,1883,217 size=700x673
2026-12-02 11:33:51 UTC  CROP  P02 P02_c02.jpg scan_box=1872,424,2435,552 size=700x159 on=G02
2026-12-02 11:33:51 UTC  CROP  P03 P03_c01.jpg scan_box=2152,593,2603,772 size=700x278
2026-12-02 11:33:51 UTC  CROP  P03 P03_c02.jpg scan_box=2192,763,2429,861 size=700x289
2026-12-02 11:33:51 UTC  CROP  P03 P03_c03.jpg scan_box=2607,720,2949,904 size=700x377
2026-12-02 11:33:51 UTC  CROP  P04 P04_c01.jpg scan_box=1825,958,1907,1075 size=491x700
2026-12-02 11:33:52 UTC  CROP  P05 P05_c01.jpg scan_box=1611,1077,1757,1176 size=700x475
2026-12-02 11:33:52 UTC  CROP  P07 P07_c01.jpg scan_box=1962,1353,2192,1504 size=700x460
2026-12-02 11:33:52 UTC  CROP  P09 P09_c01.jpg scan_box=2047,1866,2495,2007 size=700x220
2026-12-02 11:33:52 UTC  CROP  P11 P11_c01.jpg scan_box=155,2087,270,2207 size=671x700 on=page.jpg
2026-12-02 11:34:40 UTC  CROP  P03 P03_c04.jpg scan_box=1855,665,1983,746 size=700x443
2026-12-02 11:34:41 UTC  CROP  P03 P03_c05.jpg scan_box=1794,888,1868,942 size=700x511
2026-12-02 11:35:08 UTC  READINGS  places=8 letters=15 seen_sha256=1025c1b8c69d70d6b2abddee42bb39546f69dd302286121f1b3121776d0b03ad
2026-12-02 11:36:23 UTC  CROP  P07 P07_c02.jpg scan_box=2510,1486,2643,1581 size=700x500
2026-12-02 11:40:06 UTC  APPLY  places=8 changed=6 page_sha256=aab2411a9c090d4f41a92f6aba3ab15f43b2d178ece4e3d32e69ceb6b9bc1507 answers_sha256=6d36c64cdb53c67d1a69d7320994d3b7aedb1d6f32201fd181377273ee89d691 unknown_commands=0
2026-12-02 11:40:06 UTC  DONE  all conditions hold
2026-12-02 12:29:49 UTC  DONE  all conditions hold
```
