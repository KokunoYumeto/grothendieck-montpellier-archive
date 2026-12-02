# How the run worked: Q87_01_87_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_01_87_007

Page: cote 87, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:42:51 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=13
2026-12-02 12:44:21 UTC  CROP  P02 P02_c01.jpg scan_box=686,48,877,150 size=700x374
2026-12-02 12:44:21 UTC  CROP  P04 P04_c01.jpg scan_box=473,433,817,555 size=700x248
2026-12-02 12:44:21 UTC  CROP  P04 P04_c02.jpg scan_box=868,450,1120,555 size=700x292
2026-12-02 12:44:21 UTC  CROP  P04 P04_c03.jpg scan_box=682,550,1241,670 size=700x150
2026-12-02 12:44:21 UTC  CROP  P05 P05_c01.jpg scan_box=456,651,717,738 size=700x233
2026-12-02 12:44:21 UTC  CROP  P05 P05_c02.jpg scan_box=880,718,1303,798 size=700x132
2026-12-02 12:44:22 UTC  CROP  P06 P06_c01.jpg scan_box=1007,776,1260,859 size=700x230
2026-12-02 12:44:22 UTC  CROP  P07 P07_c01.jpg scan_box=1358,780,1459,855 size=700x520
2026-12-02 12:44:22 UTC  CROP  P08 P08_c01.jpg scan_box=269,892,352,977 size=684x700
2026-12-02 12:44:22 UTC  CROP  P09 P09_c01.jpg scan_box=547,961,649,1042 size=700x556
2026-12-02 12:44:22 UTC  CROP  P11 P11_c01.jpg scan_box=1405,1562,1495,1664 size=618x700
2026-12-02 12:44:23 UTC  CROP  P12 P12_c01.jpg scan_box=1497,1657,1654,1780 size=700x548
2026-12-02 12:44:23 UTC  CROP  P13 P13_c01.jpg scan_box=1163,1895,1248,1997 size=583x700
2026-12-02 12:46:47 UTC  READINGS  places=10 letters=20 seen_sha256=f0b8857bec4a24534d1295f5b39cce5179e6510cddac3483aac1fe0dc95a5941
2026-12-02 12:50:36 UTC  CROP  X01 X01_c01.jpg scan_box=475,1699,930,1773 size=700x114 on=G03
2026-12-02 12:52:18 UTC  APPLY  places=10 changed=9 page_sha256=f17ed57631621251aa16c14bf1b3be45333b04d07653f29f5efb79321cdc4d3c answers_sha256=4ce84d3c33e5820a9fee4cda5b1716704c5da16e64971089c85e50a62f7384e2 unknown_commands=0
2026-12-02 12:52:18 UTC  DONE  all conditions hold
2026-12-02 12:55:47 UTC  DONE  all conditions hold
```
