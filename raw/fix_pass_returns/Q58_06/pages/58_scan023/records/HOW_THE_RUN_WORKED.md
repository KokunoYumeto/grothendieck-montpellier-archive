# How the run worked: Q58_06_58_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_06_58_023

Page: cote 58, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 11:22:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:56:04 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=22
2026-12-02 08:57:22 UTC  CROP  P01 P01_c01.jpg scan_box=704,262,1056,336 size=700x147
2026-12-02 08:57:22 UTC  CROP  P02 P02_c01.jpg scan_box=628,334,847,433 size=700x316
2026-12-02 08:57:22 UTC  CROP  P05 P05_c01.jpg scan_box=687,435,1292,580 size=700x168
2026-12-02 08:57:22 UTC  CROP  P06 P06_c01.jpg scan_box=1236,569,1658,676 size=700x177
2026-12-02 08:57:22 UTC  CROP  P06 P06_c02.jpg scan_box=348,559,1032,651 size=700x94
2026-12-02 08:57:22 UTC  CROP  P07 P07_c01.jpg scan_box=377,664,542,750 size=700x365
2026-12-02 08:57:23 UTC  CROP  P08 P08_c01.jpg scan_box=708,647,967,760 size=700x305
2026-12-02 08:57:23 UTC  CROP  P10 P10_c01.jpg scan_box=400,954,1382,1054 size=700x71
2026-12-02 08:57:23 UTC  CROP  P11 P11_c01.jpg scan_box=1052,1042,1222,1112 size=700x288
2026-12-02 08:57:23 UTC  CROP  P13 P13_c01.jpg scan_box=1014,1143,1148,1210 size=700x350
2026-12-02 08:57:23 UTC  CROP  P15 P15_c01.jpg scan_box=1247,1339,1411,1419 size=700x341
2026-12-02 08:57:24 UTC  CROP  P18 P18_c01.jpg scan_box=1294,1445,1436,1526 size=700x399
2026-12-02 08:57:24 UTC  CROP  P19 P19_c01.jpg scan_box=900,1604,1074,1677 size=700x294
2026-12-02 08:57:24 UTC  CROP  P20 P20_c01.jpg scan_box=1166,1678,1356,1736 size=700x214
2026-12-02 08:57:24 UTC  CROP  P21 P21_c01.jpg scan_box=974,1902,1563,1997 size=700x113
2026-12-02 08:57:24 UTC  CROP  P23 P23_c01.jpg scan_box=106,644,221,798 size=523x700
2026-12-02 08:57:25 UTC  CROP  P26 P26_c01.jpg scan_box=244,76,687,240 size=700x259
2026-12-02 08:58:59 UTC  CROP  P10 P10_c02.jpg scan_box=396,1054,677,1164 size=700x274 on=G03
2026-12-02 08:59:00 UTC  READINGS  places=16 letters=29 seen_sha256=842401a3766b01917f5fb7af838f0cc685361aa8bf287238866d53ecad170199
2026-12-02 09:27:44 UTC  APPLY  places=16 changed=9 page_sha256=d1ed17dfc021c871df01833337bf377abaf5036635bf3944137efb3dd96aff75 answers_sha256=e6edf8982d984d848c450a27a44f38ca13ee272c0c9581b977b97a6413847731 unknown_commands=0
2026-12-02 09:27:44 UTC  DONE  all conditions hold
2026-12-02 11:22:43 UTC  DONE  all conditions hold
```
