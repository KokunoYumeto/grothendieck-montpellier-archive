# How the run worked: Q157x2_33_157-2_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_33_157-2_166

Page: cote 157-2, scan 166. Written by tools/done.py from out/progress.log, 2026-12-03 18:49:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:47:05 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=15
2026-12-03 18:47:45 UTC  CROP  P01 P01_c01.jpg scan_box=835,212,1034,386 size=700x612
2026-12-03 18:47:45 UTC  CROP  P01 P01_c02.jpg scan_box=1180,211,1502,325 size=700x248
2026-12-03 18:47:45 UTC  CROP  P03 P03_c01.jpg scan_box=1608,370,1664,426 size=700x700
2026-12-03 18:47:45 UTC  CROP  P05 P05_c01.jpg scan_box=736,842,834,918 size=700x543
2026-12-03 18:47:45 UTC  CROP  P13 P13_c01.jpg scan_box=1362,1673,1509,1790 size=700x557
2026-12-03 18:47:46 UTC  CROP  P15 P15_c01.jpg scan_box=347,2057,708,2156 size=700x192
2026-12-03 18:48:29 UTC  READINGS  places=5 letters=5 seen_sha256=16f44ad84c4c85035bb779869ecc3ca6758f75b35b3e26c9b61fcc7320e24032
2026-12-03 18:49:48 UTC  APPLY  places=5 changed=4 page_sha256=2bef58449bb1acf6e7b9fdb642c398efd17f074e38d3c2a68b500acf051315fe answers_sha256=bf44804cf8390e5f584e63a85c6df57224aa4f3f2b6d46f3d3fd163190b57629 unknown_commands=0
2026-12-03 18:49:48 UTC  DONE  all conditions hold
```
