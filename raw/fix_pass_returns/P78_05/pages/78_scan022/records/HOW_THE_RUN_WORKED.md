# How the run worked: P78_05_78_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_05_78_022

Page: cote 78, scan 22. Written by tools/done.py from out/progress.log, 2026-12-01 18:35:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:32:07 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=17
2026-12-01 18:32:44 UTC  CROP  P02 P02_c01.jpg scan_box=743,18,1164,95 size=700x128
2026-12-01 18:32:45 UTC  CROP  P02 P02_c02.jpg scan_box=1144,18,1626,100 size=700x119
2026-12-01 18:32:46 UTC  CROP  P03 P03_c01.jpg scan_box=1382,95,1520,157 size=700x314
2026-12-01 18:32:46 UTC  CROP  P05 P05_c01.jpg scan_box=1506,152,1628,249 size=700x557
2026-12-01 18:32:47 UTC  CROP  P08 P08_c01.jpg scan_box=1145,496,1426,593 size=700x242
2026-12-01 18:32:48 UTC  CROP  P09 P09_c01.jpg scan_box=297,621,654,703 size=700x161
2026-12-01 18:32:48 UTC  CROP  P11 P11_c01.jpg scan_box=1143,712,1243,780 size=700x476
2026-12-01 18:32:49 UTC  CROP  P12 P12_c01.jpg scan_box=836,813,980,916 size=700x501
2026-12-01 18:32:49 UTC  CROP  P15 P15_c01.jpg scan_box=337,1297,455,1385 size=700x522
2026-12-01 18:32:50 UTC  CROP  P04 P04_c01.jpg scan_box=740,187,956,277 size=700x292
2026-12-01 18:32:50 UTC  CROP  P06 P06_c01.jpg scan_box=828,286,908,385 size=566x700
2026-12-01 18:32:50 UTC  CROP  P10 P10_c01.jpg scan_box=288,751,458,812 size=700x251
2026-12-01 18:33:33 UTC  READINGS  places=14 letters=28 seen_sha256=2f175d30c3fdabe908da829d136769272c8eb5b0af86a80eb4fb95720a858532
2026-12-01 18:34:18 UTC  CROP  P02 P02_c03.jpg scan_box=743,18,850,86 size=700x445
2026-12-01 18:34:18 UTC  CROP  P05 P05_c02.jpg scan_box=285,291,655,376 size=700x161
2026-12-01 18:34:19 UTC  CROP  P12 P12_c02.jpg scan_box=901,814,1045,921 size=700x520
2026-12-01 18:34:19 UTC  CROP  P02 P02_c04.jpg scan_box=987,19,1286,92 size=700x171
2026-12-01 18:35:37 UTC  APPLY  places=14 changed=2 page_sha256=f537e7de88bd9b0975e613f9a3a11a4b7773a9e8b101d8b4474b005e877ff064 answers_sha256=0b77a5c831c67542b3b27881c7440338890a7149330a07913322964adf5881d4 unknown_commands=0
2026-12-01 18:35:37 UTC  DONE  all conditions hold
```
