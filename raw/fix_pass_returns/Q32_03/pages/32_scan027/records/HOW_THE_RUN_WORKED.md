# How the run worked: Q32_03_32_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_03_32_027

Page: cote 32, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 16:14:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:22 UTC  PLACES  places=7 pictures=3 his=2 placed_by_map=20
2026-12-03 16:09:17 UTC  CROP  P01 P01_c01.jpg scan_box=1035,22,1194,67 size=700x198
2026-12-03 16:09:17 UTC  CROP  P07 P07_c01.jpg scan_box=348,199,485,267 size=700x347
2026-12-03 16:09:18 UTC  CROP  P08 P08_c01.jpg scan_box=722,288,887,352 size=700x272
2026-12-03 16:09:18 UTC  CROP  P14 P14_c01.jpg scan_box=1225,613,1354,661 size=700x260
2026-12-03 16:09:18 UTC  CROP  P15 P15_c01.jpg scan_box=1359,610,1427,668 size=700x597
2026-12-03 16:09:18 UTC  CROP  P19 P19_c01.jpg scan_box=665,987,735,1061 size=662x700
2026-12-03 16:09:18 UTC  CROP  P19 P19_c02.jpg scan_box=747,984,1075,1061 size=700x164
2026-12-03 16:09:19 UTC  CROP  P20 P20_c01.jpg scan_box=631,1073,769,1134 size=700x309
2026-12-03 16:10:08 UTC  READINGS  places=7 letters=14 seen_sha256=2b6c35f5f5845c0f1a6f122947b87ea274a73ae37e8f90329375562078b42a0a
2026-12-03 16:11:24 UTC  CROP  P07 P07_c02.jpg scan_box=839,200,962,263 size=700x359
2026-12-03 16:13:11 UTC  APPLY  places=7 changed=5 page_sha256=9cb929fde34eade66e93ecb4ec10bc240b924b7eaecbeb5d91d1d31e2659f163 answers_sha256=51f522f7328057b8b07392c94efb48b0bd592660fa739142ad6a7908ddf41c29 unknown_commands=0
2026-12-03 16:13:11 UTC  DONE  all conditions hold
2026-12-03 16:14:27 UTC  DONE  all conditions hold
2026-12-03 16:14:28 UTC  DONE  all conditions hold
```
