# How the run worked: N34_06_34_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_06_34_069

Page: cote 34, scan 69. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:41:11 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=7
2026-12-01 17:42:08 UTC  CROP  P03 P03_c01.jpg scan_box=800,156,934,210 size=700x282
2026-12-01 17:42:09 UTC  CROP  P04 P04_c01.jpg scan_box=428,210,665,285 size=700x222
2026-12-01 17:42:10 UTC  CROP  P06 P06_c01.jpg scan_box=554,500,921,585 size=700x162
2026-12-01 17:42:11 UTC  CROP  P07 P07_c01.jpg scan_box=1215,497,1438,577 size=700x251
2026-12-01 17:42:12 UTC  CROP  P10 P10_c01.jpg scan_box=948,577,1123,642 size=700x260
2026-12-01 17:42:46 UTC  CROP  P08 P08_c01.jpg scan_box=439,619,518,681 size=700x549
2026-12-01 17:42:46 UTC  CROP  P11 P11_c01.jpg scan_box=638,697,731,756 size=700x444
2026-12-01 17:43:02 UTC  READINGS  places=5 letters=10 seen_sha256=fcbe37a636538a131cc715ac81389f6762a14e336e2830ee37d24dc4b0a83f45
2026-12-01 17:44:13 UTC  APPLY  places=5 changed=2 page_sha256=c32c44d434aff49d2c80201d492c579021ec7a0618719ed73b1f9447ddab3cbc answers_sha256=f33b5f01c3849def3c98bf409a3485ecb42eeae672cd969693a592855e848c2f unknown_commands=0
2026-12-01 17:44:13 UTC  DONE  all conditions hold
2026-12-01 18:11:17 UTC  DONE  all conditions hold
```
