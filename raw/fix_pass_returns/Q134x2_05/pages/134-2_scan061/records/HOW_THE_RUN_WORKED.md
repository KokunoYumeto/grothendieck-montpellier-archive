# How the run worked: Q134x2_05_134-2_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_05_134-2_061

Page: cote 134-2, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| PLAIN | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:11 UTC  PLACES  places=12 pictures=8 his=2 placed_by_map=30
2026-12-02 12:21:33 UTC  CROP  P02 P02_c01.jpg scan_box=1029,243,1496,315 size=700x108
2026-12-02 12:21:33 UTC  CROP  P03 P03_c01.jpg scan_box=1017,272,1458,320 size=700x76
2026-12-02 12:21:33 UTC  CROP  P05 P05_c01.jpg scan_box=845,330,980,396 size=700x342
2026-12-02 12:21:33 UTC  CROP  P05 P05_c02.jpg scan_box=990,325,1147,402 size=700x343
2026-12-02 12:21:33 UTC  CROP  P07 P07_c01.jpg scan_box=1379,394,1487,467 size=700x473
2026-12-02 12:21:34 UTC  CROP  P08 P08_c01.jpg scan_box=1398,399,1484,471 size=700x586
2026-12-02 12:21:34 UTC  CROP  P15 P15_c01.jpg scan_box=1191,1007,1246,1064 size=675x700
2026-12-02 12:21:34 UTC  CROP  P21 P21_c01.jpg scan_box=1228,1670,1475,1733 size=700x179
2026-12-02 12:21:34 UTC  CROP  P22 P22_c01.jpg scan_box=1035,1779,1529,1857 size=700x111
2026-12-02 12:21:34 UTC  CROP  P24 P24_c01.jpg scan_box=200,1912,788,2002 size=700x107
2026-12-02 12:21:34 UTC  CROP  P28 P28_c01.jpg scan_box=1311,2011,1449,2062 size=700x259
2026-12-02 12:21:34 UTC  CROP  P36 P36_c01.jpg scan_box=28,372,184,458 size=700x386 on=G02
2026-12-02 12:21:35 UTC  CROP  P37 P37_c01.jpg scan_box=36,1927,324,2006 size=700x192 on=G08
2026-12-02 12:23:02 UTC  READINGS  places=12 letters=24 seen_sha256=a07f48751018951d31175af2a66e51a6f5a980c294fad86d1ec0f0558f48783f
2026-12-02 12:25:14 UTC  CROP  X01 X01_c01.jpg scan_box=724,114,835,201 size=700x549 on=page.jpg
2026-12-02 12:25:14 UTC  CROP  X02 X02_c01.jpg scan_box=1392,397,1486,468 size=700x529 on=G02
2026-12-02 12:25:14 UTC  CROP  X03 X03_c01.jpg scan_box=737,375,992,428 size=700x145 on=G02
2026-12-02 12:25:15 UTC  CROP  X04 X04_c01.jpg scan_box=794,1911,980,1965 size=700x203 on=G08
2026-12-02 12:27:36 UTC  APPLY  places=12 changed=11 page_sha256=47f73d8dcde21c72254ed0dadb0e5a6acbf636f939b52e1b025c9a4a4c1a7de2 answers_sha256=5863aaadf353f7bd05e3d77afdb5949927a0934f2692aef8213905b75322fd5c unknown_commands=0
2026-12-02 12:27:37 UTC  DONE  all conditions hold
2026-12-02 12:45:50 UTC  APPLY  places=12 changed=11 page_sha256=47f73d8dcde21c72254ed0dadb0e5a6acbf636f939b52e1b025c9a4a4c1a7de2 answers_sha256=5863aaadf353f7bd05e3d77afdb5949927a0934f2692aef8213905b75322fd5c unknown_commands=0
2026-12-02 12:45:50 UTC  DONE  all conditions hold
2026-12-02 12:52:31 UTC  APPLY  places=12 changed=10 page_sha256=cf741288d56ca6bc3a129dc30a12bd5a2d63a7e8c319caef9f7e934013213301 answers_sha256=8fb6c8dae80a1696b06d043406a371e317cf8a1987beeb18b28b998c14a0375e unknown_commands=0
2026-12-02 12:52:31 UTC  DONE  all conditions hold
2026-12-02 12:54:06 UTC  DONE  all conditions hold
```
