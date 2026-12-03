# How the run worked: Q137_04_137_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_04_137_013

Page: cote 137, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 14:15:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:08:52 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=21
2026-12-03 14:09:30 UTC  CROP  P02 P02_c01.jpg scan_box=830,91,1055,175 size=700x261
2026-12-03 14:09:31 UTC  CROP  P03 P03_c01.jpg scan_box=989,108,1108,169 size=700x359
2026-12-03 14:09:31 UTC  CROP  P04 P04_c01.jpg scan_box=1067,83,1334,201 size=700x309
2026-12-03 14:09:32 UTC  CROP  P06 P06_c01.jpg scan_box=466,235,1222,317 size=700x76
2026-12-03 14:09:32 UTC  CROP  P07 P07_c01.jpg scan_box=738,319,900,382 size=700x272
2026-12-03 14:09:33 UTC  CROP  P08 P08_c01.jpg scan_box=938,317,1171,385 size=700x204
2026-12-03 14:09:33 UTC  CROP  P09 P09_c01.jpg scan_box=613,392,809,472 size=700x286
2026-12-03 14:09:33 UTC  CROP  P10 P10_c01.jpg scan_box=871,387,1004,457 size=700x368
2026-12-03 14:09:34 UTC  CROP  P11 P11_c01.jpg scan_box=428,470,623,565 size=700x341
2026-12-03 14:09:34 UTC  CROP  P13 P13_c01.jpg scan_box=502,671,851,745 size=700x148
2026-12-03 14:09:35 UTC  CROP  P17 P17_c01.jpg scan_box=677,1106,825,1176 size=700x331
2026-12-03 14:09:35 UTC  CROP  P19 P19_c01.jpg scan_box=393,1272,737,1325 size=700x108 on=G04
2026-12-03 14:09:36 UTC  CROP  P20 P20_c01.jpg scan_box=860,1361,1181,1542 size=700x395 on=G04
2026-12-03 14:09:36 UTC  CROP  P21 P21_c01.jpg scan_box=713,1673,1332,1807 size=700x152
2026-12-03 14:10:46 UTC  READINGS  places=14 letters=27 seen_sha256=35b19771a13c4278a18ae535eb0da0a7b3cb5d5d0c9283f795628dbc3603cfd7
2026-12-03 14:12:33 UTC  CROP  X01 X01_c01.jpg scan_box=764,157,999,210 size=700x158 on=G01
2026-12-03 14:15:14 UTC  APPLY  places=14 changed=10 page_sha256=255d0ba11cbaace975e0a4bc6db2a28d5fd3b9c5d7196536768cc08e7c681229 answers_sha256=08634ad889a38860393fa3a3f91317605094c2c57955e20b3e8ef275c543a859 unknown_commands=0
2026-12-03 14:15:14 UTC  DONE  all conditions hold
```
