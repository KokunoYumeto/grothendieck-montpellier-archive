# How the run worked: Q29_09_29_217

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_09_29_217

Page: cote 29, scan 217. Written by tools/done.py from out/progress.log, 2026-12-03 14:17:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:12:54 UTC  PLACES  places=6 pictures=2 his=3 placed_by_map=16
2026-12-03 14:13:57 UTC  CROP  P08 P08_c01.jpg scan_box=1483,342,1625,407 size=700x320
2026-12-03 14:13:57 UTC  CROP  P09 P09_c01.jpg scan_box=1200,389,1465,458 size=700x182
2026-12-03 14:13:57 UTC  CROP  P11 P11_c01.jpg scan_box=1271,497,1425,550 size=700x241
2026-12-03 14:13:57 UTC  CROP  P13 P13_c01.jpg scan_box=1395,577,1584,659 size=700x304
2026-12-03 14:13:57 UTC  CROP  P16 P16_c01.jpg scan_box=1462,686,1622,763 size=700x337
2026-12-03 14:13:58 UTC  CROP  P17 P17_c01.jpg scan_box=129,404,675,594 size=700x244 on=G02
2026-12-03 14:13:58 UTC  CROP  X01 X01_c01.jpg scan_box=976,551,1358,607 size=700x103 on=G02
2026-12-03 14:15:20 UTC  CROP  P09 P09_c02.jpg scan_box=1203,393,1281,453 size=700x538
2026-12-03 14:15:44 UTC  READINGS  places=6 letters=12 seen_sha256=c85f3d926efcda72d79221ec52a43f163bedeb76db48ac918b3f9ef83fe3485a
2026-12-03 14:17:48 UTC  APPLY  places=6 changed=4 page_sha256=47017772a7074b13dbc7cde1b604ca7074212a941e837496fda388ecbbb91247 answers_sha256=343172418308981c2e9a62df5c5a0ae79cbb6824a32daa340d0f10e3f63c6f05 unknown_commands=0
2026-12-03 14:17:48 UTC  DONE  all conditions hold
```
