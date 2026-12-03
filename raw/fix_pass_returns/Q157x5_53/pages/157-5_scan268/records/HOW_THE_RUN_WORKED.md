# How the run worked: Q157x5_53_157-5_268

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_53_157-5_268

Page: cote 157-5, scan 268. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:13:16 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=29
2026-12-03 17:14:48 UTC  CROP  P03 P03_c01.jpg scan_box=1382,151,1581,218 size=700x236
2026-12-03 17:14:49 UTC  CROP  P04 P04_c01.jpg scan_box=563,334,714,442 size=700x501
2026-12-03 17:14:49 UTC  CROP  P10 P10_c01.jpg scan_box=233,779,364,849 size=700x374
2026-12-03 17:14:49 UTC  CROP  P14 P14_c01.jpg scan_box=735,983,962,1114 size=700x404
2026-12-03 17:14:49 UTC  CROP  P14 P14_c02.jpg scan_box=958,944,1132,1076 size=700x531
2026-12-03 17:14:49 UTC  CROP  P17 P17_c01.jpg scan_box=550,1381,1117,1481 size=700x123
2026-12-03 17:14:49 UTC  CROP  P29 P29_c01.jpg scan_box=919,2005,1113,2148 size=700x516
2026-12-03 17:14:50 UTC  CROP  P29 P29_c02.jpg scan_box=1215,1965,1420,2094 size=700x440
2026-12-03 17:14:50 UTC  CROP  P30 P30_c01.jpg scan_box=109,594,274,716 size=700x518
2026-12-03 17:14:50 UTC  CROP  P30 P30_c02.jpg scan_box=293,317,537,498 size=700x519
2026-12-03 17:14:50 UTC  CROP  P31 P31_c01.jpg scan_box=1427,1700,1687,2179 size=380x700 on=page.jpg
2026-12-03 17:16:21 UTC  READINGS  places=8 letters=8 seen_sha256=c5ada7ae99bcbe97773d5adecad0566219691ca70ddad779e1e1dca9f5415137
2026-12-03 17:18:33 UTC  APPLY  places=8 changed=5 page_sha256=273556b9d6eb594ee7dd4ce7e98c79c0673b207000689f171ea77fff5607175e answers_sha256=a129c5b3706cf8ab7e0cf917b6693149ecfc38b12fc74a8779b5ef0905c8da4c unknown_commands=0
2026-12-03 17:18:33 UTC  DONE  all conditions hold
```
