# How the run worked: Q138_09_138_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_09_138_049

Page: cote 138, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 13:52:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:20:08 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=13
2026-12-02 13:21:29 UTC  CROP  P01 P01_c01.jpg scan_box=218,36,399,118 size=700x317
2026-12-02 13:21:29 UTC  CROP  P02 P02_c01.jpg scan_box=370,121,580,193 size=700x240
2026-12-02 13:21:29 UTC  CROP  P03 P03_c01.jpg scan_box=232,220,611,302 size=700x151
2026-12-02 13:21:29 UTC  CROP  P04 P04_c01.jpg scan_box=630,557,822,649 size=700x335
2026-12-02 13:21:29 UTC  CROP  P04 P04_c02.jpg scan_box=1234,362,1558,490 size=700x277 on=page.jpg
2026-12-02 13:21:30 UTC  CROP  P05 P05_c01.jpg scan_box=175,725,433,827 size=700x277
2026-12-02 13:21:30 UTC  CROP  P06 P06_c01.jpg scan_box=1007,798,1198,862 size=700x235
2026-12-02 13:21:30 UTC  CROP  P07 P07_c01.jpg scan_box=216,906,425,991 size=700x285
2026-12-02 13:21:30 UTC  CROP  P07 P07_c02.jpg scan_box=874,878,1125,973 size=700x265
2026-12-02 13:21:30 UTC  CROP  P08 P08_c01.jpg scan_box=183,1179,609,1462 size=700x465 on=page.jpg
2026-12-02 13:21:30 UTC  CROP  P11 P11_c01.jpg scan_box=656,1684,919,1763 size=700x210
2026-12-02 13:21:31 UTC  CROP  P12 P12_c01.jpg scan_box=1191,1684,1592,1779 size=700x166
2026-12-02 13:21:31 UTC  CROP  P13 P13_c01.jpg scan_box=953,1732,1194,1881 size=700x433
2026-12-02 13:21:31 UTC  CROP  P13 P13_c02.jpg scan_box=1085,1853,1458,1922 size=700x129
2026-12-02 13:22:34 UTC  CROP  P08 P08_c02.jpg scan_box=207,1398,617,1717 size=700x545 on=page.jpg
2026-12-02 13:23:39 UTC  READINGS  places=11 letters=22 seen_sha256=01f968056cc83c29f4c0740724a9021eae88051ad8320b4d5d2c6c34eb2350d2
2026-12-02 13:26:00 UTC  APPLY  places=11 changed=4 page_sha256=b327bd42fe3144e486dc773a37fb7bf2a153a9ea0110a77625d53fdc39905fec answers_sha256=11b12342920ced9734adef4f503ca66d4a338ccad779835267bed83e7b26f958 unknown_commands=0
2026-12-02 13:26:00 UTC  DONE  all conditions hold
2026-12-02 13:52:31 UTC  DONE  all conditions hold
```
