# How the run worked: Q84_12_84_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_12_84_109

Page: cote 84, scan 109. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:02 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=14
2026-12-02 11:35:21 UTC  CROP  P01 P01_c01.jpg scan_box=399,143,703,201 size=700x134
2026-12-02 11:35:21 UTC  CROP  P01 P01_c02.jpg scan_box=772,143,854,192 size=700x418
2026-12-02 11:35:21 UTC  CROP  P02 P02_c01.jpg scan_box=706,309,868,366 size=700x246
2026-12-02 11:35:21 UTC  CROP  P02 P02_c02.jpg scan_box=960,381,1191,586 size=700x621
2026-12-02 11:35:22 UTC  CROP  P03 P03_c01.jpg scan_box=845,674,939,725 size=700x380
2026-12-02 11:35:22 UTC  CROP  P04 P04_c01.jpg scan_box=632,874,1016,958 size=700x153
2026-12-02 11:35:22 UTC  CROP  P05 P05_c01.jpg scan_box=1028,1029,1191,1180 size=700x648
2026-12-02 11:35:22 UTC  CROP  P06 P06_c01.jpg scan_box=386,1355,481,1424 size=700x508
2026-12-02 11:35:22 UTC  CROP  P07 P07_c01.jpg scan_box=393,1521,489,1598 size=700x561
2026-12-02 11:35:23 UTC  CROP  P08 P08_c01.jpg scan_box=571,1572,977,1665 size=700x160 on=G04
2026-12-02 11:35:23 UTC  CROP  P10 P10_c01.jpg scan_box=323,1695,885,1773 size=700x97 on=G04
2026-12-02 11:35:23 UTC  CROP  P12 P12_c01.jpg scan_box=853,1718,1146,1794 size=700x182 on=G04
2026-12-02 11:35:23 UTC  CROP  P14 P14_c01.jpg scan_box=537,1892,1001,2014 size=700x184
2026-12-02 11:35:23 UTC  CROP  P14 P14_c02.jpg scan_box=528,2013,1006,2118 size=700x154
2026-12-02 11:35:23 UTC  CROP  P15 P15_c01.jpg scan_box=1238,1873,1659,1971 size=700x163 on=G04
2026-12-02 11:35:24 UTC  CROP  P16 P16_c01.jpg scan_box=1233,1976,1652,2119 size=700x239 on=G04
2026-12-02 11:36:00 UTC  CROP  P02 P02_c03.jpg scan_box=414,317,647,476 size=700x478
2026-12-02 11:36:46 UTC  READINGS  places=13 letters=26 seen_sha256=68794eeb43f8c93718f1e1c8f3918f123bcd6a3c20f197a00bdce0420bb92458
2026-12-02 11:39:58 UTC  APPLY  places=13 changed=3 page_sha256=1ac8f8c5c66dcda1d375e4d17696b01df700343a8f3c390aaa61ed8602179bfc answers_sha256=95dbd7952f378d2bbc78d2a005e962e5f60eaa0a1058546d5782197bf7bfe661 unknown_commands=0
2026-12-02 11:39:58 UTC  DONE  all conditions hold
2026-12-02 12:18:43 UTC  DONE  all conditions hold
```
