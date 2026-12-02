# How the run worked: Q158_11_158_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_11_158_068

Page: cote 158, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:12:36 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=5
2026-12-02 13:13:14 UTC  CROP  P02 P02_c01.jpg scan_box=694,411,854,707 size=378x700 on=page.jpg
2026-12-02 13:13:15 UTC  CROP  P02 P02_c02.jpg scan_box=285,890,498,1084 size=700x638
2026-12-02 13:13:15 UTC  CROP  P03 P03_c01.jpg scan_box=634,867,802,985 size=700x492
2026-12-02 13:13:16 UTC  CROP  P04 P04_c01.jpg scan_box=827,796,1065,1067 size=615x700
2026-12-02 13:13:16 UTC  CROP  P04 P04_c02.jpg scan_box=1010,953,1287,1251 size=651x700
2026-12-02 13:13:17 UTC  CROP  P05 P05_c01.jpg scan_box=276,1299,751,1418 size=700x175
2026-12-02 13:13:17 UTC  CROP  P05 P05_c02.jpg scan_box=969,1350,1142,1457 size=700x433
2026-12-02 13:13:37 UTC  CROP  P04 P04_c03.jpg scan_box=1066,898,1203,1007 size=700x557
2026-12-02 13:14:01 UTC  READINGS  places=4 letters=8 seen_sha256=073c34a246ff22cb1bfd50dc7d8faf629dd670742f0802036f7f97be7533cf25
2026-12-02 13:15:53 UTC  APPLY  places=4 changed=4 page_sha256=b2d7b971d69ea513c9885b5c3edd3f124a616cd82d6ed8380fef36eb45c67cd4 answers_sha256=7ba3aa3be01c4ee2a6d052e7b9e4516302dfbfc55b2c4188907e7d71629fdd97 unknown_commands=0
2026-12-02 13:15:54 UTC  DONE  all conditions hold
2026-12-02 13:30:51 UTC  DONE  all conditions hold
```
