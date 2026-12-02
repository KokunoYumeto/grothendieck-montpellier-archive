# How the run worked: Q98_04_98_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_04_98_031

Page: cote 98, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: X04 (none (G04 x1.00)).

## The log

```
2026-12-02 08:43:22 UTC  PLACES  places=17 pictures=8 his=0 placed_by_map=24
2026-12-02 08:44:23 UTC  CROP  P02 P02_c01.jpg scan_box=777,20,884,116 size=700x628
2026-12-02 08:44:23 UTC  CROP  P03 P03_c01.jpg scan_box=758,215,1030,310 size=700x244
2026-12-02 08:44:23 UTC  CROP  P04 P04_c01.jpg scan_box=319,302,427,393 size=700x590
2026-12-02 08:44:23 UTC  CROP  P05 P05_c01.jpg scan_box=591,320,769,387 size=700x263
2026-12-02 08:44:23 UTC  CROP  P08 P08_c01.jpg scan_box=322,610,870,673 size=700x80
2026-12-02 08:44:24 UTC  CROP  P09 P09_c01.jpg scan_box=1177,583,1566,671 size=700x158
2026-12-02 08:44:24 UTC  CROP  P10 P10_c01.jpg scan_box=1215,739,1323,826 size=700x564
2026-12-02 08:44:24 UTC  CROP  P12 P12_c01.jpg scan_box=464,879,655,964 size=700x312
2026-12-02 08:44:24 UTC  CROP  P14 P14_c01.jpg scan_box=827,984,953,1062 size=700x433
2026-12-02 08:44:24 UTC  CROP  P17 P17_c01.jpg scan_box=1218,1081,1325,1164 size=700x543
2026-12-02 08:44:24 UTC  CROP  P19 P19_c01.jpg scan_box=975,1348,1252,1444 size=700x243
2026-12-02 08:44:25 UTC  CROP  P20 P20_c01.jpg scan_box=1052,1622,1144,1703 size=700x616
2026-12-02 08:44:25 UTC  CROP  P21 P21_c01.jpg scan_box=553,1737,647,1819 size=700x611
2026-12-02 08:44:25 UTC  CROP  P22 P22_c01.jpg scan_box=891,1695,1137,1808 size=700x322
2026-12-02 08:44:25 UTC  CROP  P23 P23_c01.jpg scan_box=765,1843,1001,1932 size=700x264
2026-12-02 08:44:25 UTC  CROP  P24 P24_c01.jpg scan_box=992,2033,1098,2119 size=700x568
2026-12-02 08:44:25 UTC  CROP  P25 P25_c01.jpg scan_box=47,1522,513,1871 size=700x524
2026-12-02 08:44:25 UTC  CROP  P25 P25_c02.jpg scan_box=55,1764,520,2127 size=700x546
2026-12-02 08:45:41 UTC  READINGS  places=17 letters=32 seen_sha256=defb815428e03e2ef7e70aaad9503be59fdfc17b21c19fa3f1d22c4a2bbbb1ae
2026-12-02 08:46:46 UTC  CROP  P23 P23_c02.jpg scan_box=566,1824,718,1931 size=700x493
2026-12-02 08:46:46 UTC  CROP  X01 X01_c01.jpg scan_box=1289,63,1544,152 size=700x244 on=G01
2026-12-02 08:46:47 UTC  CROP  X02 X02_c01.jpg scan_box=1205,465,1423,588 size=700x395 on=G03
2026-12-02 08:46:47 UTC  CROP  X03 X03_c01.jpg scan_box=1092,602,1661,691 size=700x109 on=page.jpg
2026-12-02 08:50:14 UTC  APPLY  places=17 changed=15 page_sha256=75dbca2d564724099e8967243471852005d021e8fb549692979cad13348919bd answers_sha256=927ca30971c001a5a6df506033462ee2b6e7aaa5ad7c9e7c005ab17f96d430e0 unknown_commands=0
2026-12-02 08:50:14 UTC  DONE  all conditions hold
2026-12-02 09:02:45 UTC  APPLY  places=17 changed=15 page_sha256=194e33d6ea8f0a49787a6a5274766fe251a2be268e36c43c2956fffa73565dec answers_sha256=a1ebd1bd72e8ead579877f5c031e42e25b99c3394d46309d0ed8c61c7fe496b4 unknown_commands=0
2026-12-02 09:02:45 UTC  DONE  all conditions hold
2026-12-02 09:07:40 UTC  DONE  all conditions hold
```
