# How the run worked: Q57_12_57_186

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_12_57_186

Page: cote 57, scan 186. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:25 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=16
2026-12-03 15:29:10 UTC  CROP  P01 P01_c01.jpg scan_box=923,266,1077,346 size=700x364
2026-12-03 15:29:10 UTC  CROP  P02 P02_c01.jpg scan_box=1093,269,1430,362 size=700x193
2026-12-03 15:29:10 UTC  CROP  P09 P09_c01.jpg scan_box=867,1165,1433,1286 size=700x150
2026-12-03 15:29:10 UTC  CROP  P10 P10_c01.jpg scan_box=646,1327,765,1412 size=700x500
2026-12-03 15:29:11 UTC  CROP  P15 P15_c01.jpg scan_box=1444,1838,1610,1918 size=700x337
2026-12-03 15:29:11 UTC  CROP  P16 P16_c01.jpg scan_box=1394,2034,1568,2150 size=700x467
2026-12-03 15:30:02 UTC  READINGS  places=6 letters=12 seen_sha256=26870fed03a58a312687b568de561797cd974c328d77f0df08f1270c5a0a6def
2026-12-03 15:30:56 UTC  CROP  P11 P11_c01.jpg scan_box=935,1314,1049,1395 size=700x497 on=G03
2026-12-03 15:30:56 UTC  CROP  X01 X01_c01.jpg scan_box=1028,2045,1115,2125 size=700x644 on=G05
2026-12-03 15:32:03 UTC  APPLY  places=6 changed=1 page_sha256=f4d00c8e844ee985bbf177afe69627217a4e53202778daf0086dde0fcadfb239 answers_sha256=c4b3b32093b6e4368ffc5f1eff8d7bb74c3e4fb40bc89ba092744a0dd2d7e4db unknown_commands=0
2026-12-03 15:32:03 UTC  DONE  all conditions hold
```
