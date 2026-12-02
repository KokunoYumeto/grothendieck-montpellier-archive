# How the run worked: Q127_04_127_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_04_127_020

Page: cote 127, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:35 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=6
2026-12-02 12:57:47 UTC  CROP  P01 P01_c01.jpg scan_box=441,16,724,89 size=700x181
2026-12-02 12:57:47 UTC  CROP  P01 P01_c02.jpg scan_box=561,103,977,204 size=700x170
2026-12-02 12:57:47 UTC  CROP  P01 P01_c03.jpg scan_box=291,288,848,460 size=700x216
2026-12-02 12:57:48 UTC  CROP  P02 P02_c01.jpg scan_box=278,484,559,788 size=647x700 on=G02
2026-12-02 12:57:48 UTC  CROP  P03 P03_c01.jpg scan_box=933,462,1300,534 size=700x137
2026-12-02 12:57:48 UTC  CROP  P03 P03_c02.jpg scan_box=738,521,1040,657 size=700x315
2026-12-02 12:57:48 UTC  CROP  P03 P03_c03.jpg scan_box=1091,519,1391,650 size=700x306
2026-12-02 12:57:48 UTC  CROP  P03 P03_c04.jpg scan_box=1387,467,1634,639 size=700x487 on=page.jpg
2026-12-02 12:57:49 UTC  CROP  P04 P04_c01.jpg scan_box=1088,661,1173,716 size=700x453
2026-12-02 12:57:49 UTC  CROP  P05 P05_c01.jpg scan_box=998,728,1263,839 size=700x293
2026-12-02 12:57:49 UTC  CROP  P06 P06_c01.jpg scan_box=138,785,630,912 size=700x181
2026-12-02 12:57:49 UTC  CROP  P06 P06_c02.jpg scan_box=42,910,552,1155 size=700x336
2026-12-02 12:57:49 UTC  CROP  P08 P08_c01.jpg scan_box=1379,1417,1537,1539 size=700x541
2026-12-02 12:57:50 UTC  CROP  P09 P09_c01.jpg scan_box=1347,1681,1450,1777 size=700x652
2026-12-02 12:59:32 UTC  READINGS  places=8 letters=16 seen_sha256=03bd322e569e58c7caa021a40a52dd782f5dad780787f35cb4a8d2ebb73e364c
2026-12-02 13:02:27 UTC  APPLY  places=8 changed=6 page_sha256=c7314d314c0f263d15999bebda30e5f9ad311cd123284b70430537413dbf9746 answers_sha256=8bb57e015b98fa81806dd23f7d76357f8c0429a1edaa258f59a9512c05efada6 unknown_commands=0
2026-12-02 13:02:27 UTC  DONE  all conditions hold
2026-12-02 13:26:22 UTC  DONE  all conditions hold
```
