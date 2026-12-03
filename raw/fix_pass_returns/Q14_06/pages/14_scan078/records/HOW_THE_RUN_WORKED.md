# How the run worked: Q14_06_14_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_06_14_078

Page: cote 14, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 08:51:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:39:36 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=3
2026-12-03 08:41:51 UTC  CROP  P01 P01_c01.jpg scan_box=183,21,450,171 size=700x393
2026-12-03 08:41:51 UTC  CROP  P01 P01_c02.jpg scan_box=935,79,1179,241 size=700x465
2026-12-03 08:41:51 UTC  CROP  P02 P02_c01.jpg scan_box=172,1194,532,1365 size=700x332
2026-12-03 08:41:52 UTC  CROP  P02 P02_c02.jpg scan_box=1190,1403,1431,1529 size=700x366
2026-12-03 08:41:52 UTC  CROP  P03 P03_c01.jpg scan_box=416,1995,712,2135 size=700x331
2026-12-03 08:41:52 UTC  CROP  P03 P03_c02.jpg scan_box=732,1995,972,2135 size=700x408
2026-12-03 08:44:10 UTC  READINGS  places=4 letters=7 seen_sha256=8ab80d00227d34e2a67a80fc8692b461a66e8b43ff25e76b9fa9d9e9218e4a02
2026-12-03 08:44:38 UTC  CROP  P04 P04_c01.jpg scan_box=51,1396,117,1517 size=382x700 on=G02
2026-12-03 08:49:24 UTC  APPLY-STOPPED  rows P02 and P04 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:50:13 UTC  APPLY  places=4 changed=4 page_sha256=4b1c6768d6813ddbfbdbc9def193c63b1d7e8c6cfc8eaeb67b9d200b3855bca7 answers_sha256=ebfe7e2f945af0019c5a1fca49da9a6cdd4f6df8a65150d2c9ce6a4ef84633af unknown_commands=0
2026-12-03 08:50:13 UTC  DONE  all conditions hold
2026-12-03 08:51:28 UTC  DONE  all conditions hold
```
