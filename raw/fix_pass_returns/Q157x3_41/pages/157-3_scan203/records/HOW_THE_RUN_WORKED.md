# How the run worked: Q157x3_41_157-3_203

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_41_157-3_203

Page: cote 157-3, scan 203. Written by tools/done.py from out/progress.log, 2026-12-03 18:48:35 UTC.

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
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:43:57 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=24
2026-12-03 18:44:44 UTC  CROP  P01 P01_c01.jpg scan_box=209,113,491,227 size=700x283
2026-12-03 18:44:44 UTC  CROP  P02 P02_c01.jpg scan_box=1048,303,1458,448 size=700x248
2026-12-03 18:44:44 UTC  CROP  P07 P07_c01.jpg scan_box=670,673,992,790 size=700x254
2026-12-03 18:44:44 UTC  CROP  P09 P09_c01.jpg scan_box=216,989,313,1059 size=700x505
2026-12-03 18:44:44 UTC  CROP  P13 P13_c01.jpg scan_box=737,1077,1147,1200 size=700x210
2026-12-03 18:44:44 UTC  CROP  P15 P15_c01.jpg scan_box=565,1758,796,1860 size=700x309
2026-12-03 18:44:45 UTC  CROP  P17 P17_c01.jpg scan_box=567,1871,670,1948 size=700x523
2026-12-03 18:44:45 UTC  CROP  P17 P17_c02.jpg scan_box=715,1822,1043,2047 size=700x480
2026-12-03 18:44:45 UTC  CROP  P22 P22_c01.jpg scan_box=1449,2105,1574,2175 size=700x392
2026-12-03 18:44:45 UTC  CROP  X01 X01_c01.jpg scan_box=772,2252,1021,2339 size=700x245 on=G05
2026-12-03 18:46:12 UTC  READINGS  places=8 letters=8 seen_sha256=4275afb3d4f5f79f895093a5a1e33a5c468791445e114ecbd46a72f58d697523
2026-12-03 18:46:38 UTC  CROP  P17 P17_c03.jpg scan_box=262,1894,321,1976 size=504x700
2026-12-03 18:48:35 UTC  APPLY  places=8 changed=9 page_sha256=dd8abd998bae687b2d1ceb42b5cd294d6d4f2045862a4e431555176d4aef1618 answers_sha256=abf1a961f681c7c5dd5aca2439ffc923e47b627d1050b350f26d77ef003d4f85 unknown_commands=0
2026-12-03 18:48:35 UTC  DONE  all conditions hold
```
