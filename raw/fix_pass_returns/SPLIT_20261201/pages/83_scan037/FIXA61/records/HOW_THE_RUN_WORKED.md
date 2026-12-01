# How the run worked: FIXA61_83_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA61_83_037

Page: cote 83, scan 37. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:22:56 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=6
2026-12-01 15:23:14 UTC  CROP  P01 P01_c01.jpg scan_box=849,69,1197,156 size=700x175
2026-12-01 15:23:14 UTC  CROP  P03 P03_c01.jpg scan_box=643,164,1131,235 size=700x102
2026-12-01 15:23:14 UTC  CROP  P04 P04_c01.jpg scan_box=1412,227,1481,291 size=700x649
2026-12-01 15:23:14 UTC  CROP  P05 P05_c01.jpg scan_box=1522,220,1596,294 size=700x700
2026-12-01 15:23:14 UTC  CROP  P06 P06_c01.jpg scan_box=417,344,548,409 size=700x347
2026-12-01 15:23:14 UTC  CROP  P08 P08_c01.jpg scan_box=540,505,930,583 size=700x140
2026-12-01 15:23:15 UTC  CROP  P08 P08_c02.jpg scan_box=294,441,649,612 size=700x337
2026-12-01 15:23:15 UTC  CROP  P08 P08_c03.jpg scan_box=290,626,925,708 size=700x90
2026-12-01 15:23:32 UTC  READINGS  places=6 letters=8 seen_sha256=893d5342cb820a46992593d8134d6d57652a22ec8a0db8c064a721b93e399ce9
2026-12-01 15:23:43 UTC  CROP  P03 P03_c02.jpg scan_box=982,172,1075,223 size=700x384
2026-12-01 15:23:43 UTC  CROP  P08 P08_c04.jpg scan_box=294,638,381,703 size=700x523 on=G02
2026-12-01 15:24:13 UTC  APPLY  places=6 changed=2 page_sha256=a0a2d6e9d8b4e070f8c53d842916606bd35b5d2abfb72a83d135dd317c2e44c0 answers_sha256=b00754f3690c281ff13d4f20b148e544464725444893728cb191ac129e03a7ab unknown_commands=0
2026-12-01 15:24:16 UTC  DONE  all conditions hold
2026-12-01 15:44:08 UTC  DONE  all conditions hold
```
