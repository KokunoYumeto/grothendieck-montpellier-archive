# How the run worked: Q157x4_34_157-4_173

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_34_157-4_173

Page: cote 157-4, scan 173. Written by tools/done.py from out/progress.log, 2026-12-03 17:57:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:40:02 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=21
2026-12-03 17:40:49 UTC  CROP  P01 P01_c01.jpg scan_box=636,103,864,199 size=700x295
2026-12-03 17:40:49 UTC  CROP  P02 P02_c01.jpg scan_box=791,177,1092,273 size=700x223
2026-12-03 17:40:50 UTC  CROP  P03 P03_c01.jpg scan_box=484,270,847,402 size=700x255
2026-12-03 17:40:50 UTC  CROP  P07 P07_c01.jpg scan_box=880,579,984,667 size=700x592
2026-12-03 17:40:50 UTC  CROP  P08 P08_c01.jpg scan_box=211,817,437,931 size=700x353 on=G01
2026-12-03 17:40:50 UTC  CROP  P08 P08_c02.jpg scan_box=386,703,754,819 size=700x221 on=G01
2026-12-03 17:40:50 UTC  CROP  P09 P09_c01.jpg scan_box=1161,597,1638,764 size=700x245
2026-12-03 17:40:50 UTC  CROP  P11 P11_c01.jpg scan_box=1145,804,1392,901 size=700x275
2026-12-03 17:40:51 UTC  CROP  P20 P20_c01.jpg scan_box=913,1891,1069,1975 size=700x377
2026-12-03 17:40:51 UTC  CROP  P20 P20_c02.jpg scan_box=252,2171,594,2273 size=700x209
2026-12-03 17:43:22 UTC  READINGS  places=8 letters=8 seen_sha256=c63089ab59d5044eeb3201888115c87fc2bfdd98454c7d9629380de4fe148327
2026-12-03 17:45:30 UTC  CROP  X01 X01_c01.jpg scan_box=212,517,336,612 size=700x536 on=G01
2026-12-03 17:48:54 UTC  APPLY  places=8 changed=9 page_sha256=1c39abb6e32edf4e1857670d34240c91cf94dbd5a4f77a192deb2737129e9c5a answers_sha256=8a49cf4e983e265180bc6c8ae184c514aad9ed905f56f3eb42d1a5a93dbe6152 unknown_commands=0
2026-12-03 17:48:54 UTC  DONE  all conditions hold
2026-12-03 17:57:48 UTC  DONE  all conditions hold
```
