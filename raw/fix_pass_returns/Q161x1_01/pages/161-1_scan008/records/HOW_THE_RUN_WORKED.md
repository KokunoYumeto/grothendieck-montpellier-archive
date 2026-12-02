# How the run worked: Q161x1_01_161-1_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_01_161-1_008

Page: cote 161-1, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:52:33 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=9
2026-12-02 08:53:33 UTC  CROP  P01 P01_c01.jpg scan_box=912,116,1114,206 size=700x312
2026-12-02 08:53:34 UTC  CROP  P01 P01_c02.jpg scan_box=1403,116,1623,205 size=700x283
2026-12-02 08:53:34 UTC  CROP  P02 P02_c01.jpg scan_box=1007,178,1233,276 size=700x304
2026-12-02 08:53:34 UTC  CROP  P04 P04_c01.jpg scan_box=299,346,562,446 size=700x266
2026-12-02 08:53:34 UTC  CROP  P04 P04_c02.jpg scan_box=882,314,1160,410 size=700x242
2026-12-02 08:53:34 UTC  CROP  P04 P04_c03.jpg scan_box=806,453,1405,552 size=700x116
2026-12-02 08:53:34 UTC  CROP  P05 P05_c01.jpg scan_box=1207,531,1297,598 size=700x521
2026-12-02 08:53:34 UTC  CROP  P06 P06_c01.jpg scan_box=1229,590,1400,662 size=700x295
2026-12-02 08:53:35 UTC  CROP  P07 P07_c01.jpg scan_box=625,690,702,750 size=700x545
2026-12-02 08:53:35 UTC  CROP  P08 P08_c01.jpg scan_box=1060,672,1221,744 size=700x313
2026-12-02 08:53:35 UTC  CROP  P09 P09_c01.jpg scan_box=294,774,351,834 size=665x700
2026-12-02 08:54:21 UTC  READINGS  places=8 letters=16 seen_sha256=7273ab4930129e35606089c131cc933bd2469a919b38e8df5c9d3aac0ebd0f5d
2026-12-02 08:54:53 UTC  CROP  P04 P04_c04.jpg scan_box=1456,438,1632,517 size=700x314
2026-12-02 08:57:09 UTC  APPLY  places=8 changed=2 page_sha256=e11c9927f278dde085d81ae7c8a67eaa7f31ee3a75ddc11cdc3acc110069aaab answers_sha256=b82be83f802397f20f92fab2b1e1f0de175912cd706d2e53f2f84cb3165bb2ab unknown_commands=0
2026-12-02 08:57:09 UTC  DONE  all conditions hold
2026-12-02 09:01:12 UTC  DONE  all conditions hold
```
