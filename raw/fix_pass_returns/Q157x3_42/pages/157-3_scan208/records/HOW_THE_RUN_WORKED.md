# How the run worked: Q157x3_42_157-3_208

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_42_157-3_208

Page: cote 157-3, scan 208. Written by tools/done.py from out/progress.log, 2026-12-03 17:13:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:11:30 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=27
2026-12-03 17:12:09 UTC  CROP  P01 P01_c01.jpg scan_box=425,112,921,214 size=700x144
2026-12-03 17:12:09 UTC  CROP  P03 P03_c01.jpg scan_box=270,332,426,472 size=700x628
2026-12-03 17:12:09 UTC  CROP  P05 P05_c01.jpg scan_box=946,329,1313,445 size=700x221
2026-12-03 17:12:10 UTC  CROP  P06 P06_c01.jpg scan_box=533,462,642,544 size=700x527
2026-12-03 17:12:10 UTC  CROP  P07 P07_c01.jpg scan_box=560,646,1130,776 size=700x160
2026-12-03 17:12:10 UTC  CROP  P10 P10_c01.jpg scan_box=1320,794,1421,919 size=566x700
2026-12-03 17:12:10 UTC  CROP  P11 P11_c01.jpg scan_box=696,912,1118,1037 size=700x207
2026-12-03 17:12:10 UTC  CROP  P15 P15_c01.jpg scan_box=525,1199,897,1322 size=700x231
2026-12-03 17:12:10 UTC  CROP  P18 P18_c01.jpg scan_box=1095,1400,1211,1495 size=700x573
2026-12-03 17:12:11 UTC  CROP  P25 P25_c01.jpg scan_box=760,1786,1138,1895 size=700x202
2026-12-03 17:12:11 UTC  CROP  P26 P26_c01.jpg scan_box=962,1933,1321,2015 size=700x160
2026-12-03 17:12:11 UTC  CROP  P27 P27_c01.jpg scan_box=1044,1897,1244,1953 size=700x196
2026-12-03 17:12:11 UTC  CROP  X01 X01_c01.jpg scan_box=1333,653,1507,761 size=700x434 on=G01
2026-12-03 17:12:56 UTC  READINGS  places=12 letters=12 seen_sha256=64e9ca9eb82713430c44f298e247c4f96e7a6018adca8bb846b04849c5d32545
2026-12-03 17:13:49 UTC  APPLY  places=12 changed=10 page_sha256=af1be917530a28e15dfa17d671401dc56a7bb4ea0e3318f0754b500b3ff65f71 answers_sha256=3f896d4df4e6c1956d6a0fe4d9985798d65046dfa3a43f208c9be35fb019092e unknown_commands=0
2026-12-03 17:13:49 UTC  DONE  all conditions hold
```
