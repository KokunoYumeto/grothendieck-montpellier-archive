# How the run worked: Q134x2_26_134-2_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_26_134-2_113

Page: cote 134-2, scan 113. Written by tools/done.py from out/progress.log, 2026-12-02 14:18:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:34:41 UTC  PLACES  places=7 pictures=8 his=0 placed_by_map=16
2026-12-02 13:35:42 UTC  CROP  P03 P03_c01.jpg scan_box=1514,1162,1653,1218 size=700x282
2026-12-02 13:35:43 UTC  CROP  P04 P04_c01.jpg scan_box=1509,1273,1641,1327 size=700x286
2026-12-02 13:35:43 UTC  CROP  P05 P05_c01.jpg scan_box=195,1324,334,1378 size=700x272
2026-12-02 13:35:44 UTC  CROP  P06 P06_c01.jpg scan_box=931,1483,1017,1545 size=700x505
2026-12-02 13:35:44 UTC  CROP  P07 P07_c01.jpg scan_box=687,1593,807,1652 size=700x344
2026-12-02 13:35:44 UTC  CROP  P13 P13_c01.jpg scan_box=1100,2036,1162,2080 size=700x497
2026-12-02 13:35:45 UTC  CROP  P14 P14_c01.jpg scan_box=1356,2034,1618,2081 size=700x126
2026-12-02 13:37:46 UTC  READINGS  places=7 letters=7 seen_sha256=f7332345157a035ab7cb03588673f215c8954dbf224f6b5d2874060baed82786
2026-12-02 13:38:55 UTC  CROP  P14 P14_c02.jpg scan_box=1280,2035,1328,2084 size=686x700
2026-12-02 13:38:56 UTC  CROP  X01 X01_c01.jpg scan_box=1105,151,1337,215 size=700x193 on=page.jpg
2026-12-02 13:42:23 UTC  APPLY  places=7 changed=7 page_sha256=7d421d27d46c7cf0f48afd77c7e27bb608b5b335e0d5390e84e5abca54ce3ca5 answers_sha256=8af1e9f3c7dbda1b5cec0c0f164f1cc09f29642c8c0da5688d1df2af69f4f537 unknown_commands=0
2026-12-02 13:42:23 UTC  DONE  all conditions hold
2026-12-02 14:18:53 UTC  DONE  all conditions hold
```
