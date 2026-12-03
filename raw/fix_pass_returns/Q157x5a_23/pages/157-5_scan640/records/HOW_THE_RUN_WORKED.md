# How the run worked: Q157x5a_23_157-5_640

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_23_157-5_640

Page: cote 157-5, scan 640. Written by tools/done.py from out/progress.log, 2026-12-03 18:50:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:30:49 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=16
2026-12-03 18:31:49 UTC  CROP  P02 P02_c01.jpg scan_box=246,460,415,535 size=700x311
2026-12-03 18:31:49 UTC  CROP  P03 P03_c01.jpg scan_box=261,825,508,931 size=700x300
2026-12-03 18:31:49 UTC  CROP  P04 P04_c01.jpg scan_box=1203,818,1380,901 size=700x328
2026-12-03 18:31:49 UTC  CROP  P04 P04_c02.jpg scan_box=1520,807,1665,889 size=700x396
2026-12-03 18:31:49 UTC  CROP  P07 P07_c01.jpg scan_box=576,1126,698,1190 size=700x367
2026-12-03 18:31:49 UTC  CROP  P08 P08_c01.jpg scan_box=1312,1066,1444,1140 size=700x392
2026-12-03 18:31:50 UTC  CROP  P10 P10_c01.jpg scan_box=924,1224,1569,1324 size=700x109
2026-12-03 18:31:50 UTC  CROP  P12 P12_c01.jpg scan_box=1140,1540,1373,1592 size=700x156
2026-12-03 18:31:50 UTC  CROP  P13 P13_c01.jpg scan_box=436,1666,524,1713 size=700x374
2026-12-03 18:31:50 UTC  CROP  P15 P15_c01.jpg scan_box=451,1956,519,2027 size=670x700
2026-12-03 18:31:50 UTC  CROP  P15 P15_c02.jpg scan_box=656,2081,755,2162 size=700x573
2026-12-03 18:31:50 UTC  CROP  P17 P17_c01.jpg scan_box=15,534,475,1117 size=552x700 on=page.jpg
2026-12-03 18:32:34 UTC  CROP  P04 P04_c03.jpg scan_box=942,818,1049,901 size=700x543
2026-12-03 18:33:02 UTC  READINGS  places=10 letters=10 seen_sha256=e14a93c6c7a4f80d89d73244e26a52cc700bd8d078509c47d4c47b76ddec4bfb
2026-12-03 18:35:16 UTC  APPLY  places=10 changed=8 page_sha256=69b9344bc9a2f46d840b5c5195b6470f78453f286681de6d1e34de5715dd473c answers_sha256=f6e90a59ea48733fcc5baca44ad91384a7d0e4df156811e462aec1a40a33c9ce unknown_commands=0
2026-12-03 18:35:16 UTC  DONE  all conditions hold
2026-12-03 18:50:23 UTC  DONE  all conditions hold
```
