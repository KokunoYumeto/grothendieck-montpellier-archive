# How the run worked: Q52_01_52_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q52_01_52_005

Page: cote 52, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:55 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=14
2026-12-02 11:42:41 UTC  CROP  P01 P01_c01.jpg scan_box=499,161,974,376 size=700x317
2026-12-02 11:42:41 UTC  CROP  P02 P02_c01.jpg scan_box=274,592,701,766 size=700x285 on=G01
2026-12-02 11:42:42 UTC  CROP  P04 P04_c01.jpg scan_box=347,897,632,1011 size=700x280
2026-12-02 11:42:42 UTC  CROP  P04 P04_c02.jpg scan_box=740,897,1207,1012 size=700x172
2026-12-02 11:42:42 UTC  CROP  P06 P06_c01.jpg scan_box=947,1278,1380,1381 size=700x167
2026-12-02 11:42:42 UTC  CROP  P08 P08_c01.jpg scan_box=716,1507,1041,1609 size=700x220
2026-12-02 11:42:43 UTC  CROP  P09 P09_c01.jpg scan_box=316,1632,447,1726 size=700x502
2026-12-02 11:42:43 UTC  CROP  P10 P10_c01.jpg scan_box=542,1840,713,1928 size=700x360
2026-12-02 11:42:43 UTC  CROP  P11 P11_c01.jpg scan_box=788,1920,901,2000 size=700x496
2026-12-02 11:42:43 UTC  CROP  P14 P14_c01.jpg scan_box=1039,1989,1544,2093 size=700x144
2026-12-02 11:43:30 UTC  READINGS  places=9 letters=18 seen_sha256=94b61d374eb3dcbe2a5ac6a53ff754d76ae2a33409f2f43499872a871d5d0836
2026-12-02 11:45:12 UTC  CROP  P09 P09_c02.jpg scan_box=1288,1509,1391,1607 size=700x666
2026-12-02 11:45:13 UTC  CROP  X01 X01_c01.jpg scan_box=685,2024,858,2105 size=700x328 on=G05
2026-12-02 11:46:11 UTC  APPLY  places=9 changed=7 page_sha256=9a8e94d31e18fe330a66145032dad7c4e8197a33c8f9c6d7d59c6dfabc3a4c1b answers_sha256=c9c20d0cb9b54cdbb559ee900a011f1f1cf050686ca19e559b56e20892d69b45 unknown_commands=0
2026-12-02 11:46:11 UTC  DONE  all conditions hold
2026-12-02 12:10:44 UTC  APPLY  places=9 changed=7 page_sha256=9a8e94d31e18fe330a66145032dad7c4e8197a33c8f9c6d7d59c6dfabc3a4c1b answers_sha256=18a20156bfbe2c83fc2401fcd542d0df0284db175dbf161162c069697500c6ca unknown_commands=0
2026-12-02 12:10:44 UTC  DONE  all conditions hold
2026-12-02 12:14:09 UTC  DONE  all conditions hold
```
