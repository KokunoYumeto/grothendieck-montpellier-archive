# How the run worked: Q135_02_135_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_02_135_012

Page: cote 135, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:42:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:12:04 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=23
2026-12-02 09:13:15 UTC  CROP  P01 P01_c01.jpg scan_box=572,53,742,142 size=700x366
2026-12-02 09:13:15 UTC  CROP  P02 P02_c01.jpg scan_box=838,134,937,207 size=700x516
2026-12-02 09:13:16 UTC  CROP  P03 P03_c01.jpg scan_box=1213,143,1378,237 size=700x399
2026-12-02 09:13:16 UTC  CROP  P04 P04_c01.jpg scan_box=318,246,663,355 size=700x221
2026-12-02 09:13:16 UTC  CROP  P05 P05_c01.jpg scan_box=911,241,1392,331 size=700x131
2026-12-02 09:13:16 UTC  CROP  P07 P07_c01.jpg scan_box=629,441,770,497 size=700x278
2026-12-02 09:13:16 UTC  CROP  P08 P08_c01.jpg scan_box=330,467,973,564 size=700x106
2026-12-02 09:13:16 UTC  CROP  P09 P09_c01.jpg scan_box=1241,482,1428,539 size=700x213
2026-12-02 09:13:17 UTC  CROP  P10 P10_c01.jpg scan_box=23,347,339,775 size=517x700 on=page.jpg
2026-12-02 09:13:17 UTC  CROP  P10 P10_c02.jpg scan_box=23,460,170,542 size=700x390
2026-12-02 09:13:17 UTC  CROP  P13 P13_c01.jpg scan_box=832,1113,1082,1188 size=700x210
2026-12-02 09:13:17 UTC  CROP  P15 P15_c01.jpg scan_box=704,1383,783,1465 size=674x700
2026-12-02 09:13:17 UTC  CROP  P17 P17_c01.jpg scan_box=843,1661,905,1756 size=457x700
2026-12-02 09:13:17 UTC  CROP  P18 P18_c01.jpg scan_box=840,1833,970,1915 size=700x442
2026-12-02 09:13:18 UTC  CROP  P19 P19_c01.jpg scan_box=396,2049,982,2156 size=700x128 on=G05
2026-12-02 09:13:18 UTC  CROP  P20 P20_c01.jpg scan_box=416,2151,766,2238 size=700x174 on=G05
2026-12-02 09:13:18 UTC  CROP  P21 P21_c01.jpg scan_box=1189,2079,1651,2196 size=700x177
2026-12-02 09:13:18 UTC  CROP  P22 P22_c01.jpg scan_box=659,2210,831,2302 size=700x374
2026-12-02 09:13:18 UTC  CROP  P23 P23_c01.jpg scan_box=1384,2195,1619,2314 size=700x354
2026-12-02 09:13:18 UTC  CROP  P24 P24_c01.jpg scan_box=23,355,331,775 size=513x700 on=page.jpg
2026-12-02 09:14:33 UTC  READINGS  places=20 letters=36 seen_sha256=46d6ba98bd06a70abc4d30a0b5890a8ecf3581384ec19f0ac10d759b339ed36f
2026-12-02 09:15:08 UTC  CROP  P10 P10_c03.jpg scan_box=23,543,307,651 size=700x266 on=page.jpg
2026-12-02 09:15:08 UTC  CROP  P21 P21_c02.jpg scan_box=1317,2095,1604,2158 size=700x154
2026-12-02 09:18:13 UTC  APPLY  places=20 changed=6 page_sha256=cc51f6a234851fbf88d95c648a8838da87f4c69e47676376a3626e6c34b5c6ab answers_sha256=edefa75a49dae1e4c7e7a706a1ad0b33a91122be382acab2aef4d0bf8bdfc6d1 unknown_commands=0
2026-12-02 09:18:13 UTC  DONE  all conditions hold
2026-12-02 09:40:39 UTC  APPLY  places=20 changed=6 page_sha256=0ad32b139a83298758b414e2bd2d6af7d069ca928344f7ac0fd074748c3230c9 answers_sha256=811e23bd9d28ab42e4381ac6395b41f89548bbdb20399b83d18763a6ca5636f6 unknown_commands=0
2026-12-02 09:40:40 UTC  DONE  all conditions hold
2026-12-02 09:42:16 UTC  DONE  all conditions hold
```
