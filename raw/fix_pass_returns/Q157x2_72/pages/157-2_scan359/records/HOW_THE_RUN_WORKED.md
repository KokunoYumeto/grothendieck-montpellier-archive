# How the run worked: Q157x2_72_157-2_359

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_72_157-2_359

Page: cote 157-2, scan 359. Written by tools/done.py from out/progress.log, 2026-12-03 16:50:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:29:41 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=10
2026-12-03 16:30:16 UTC  CROP  P01 P01_c01.jpg scan_box=800,125,889,179 size=700x425
2026-12-03 16:30:16 UTC  CROP  P02 P02_c01.jpg scan_box=1137,112,1272,182 size=700x363
2026-12-03 16:30:16 UTC  CROP  P05 P05_c01.jpg scan_box=537,593,627,662 size=700x537
2026-12-03 16:30:16 UTC  CROP  P07 P07_c01.jpg scan_box=336,974,415,1030 size=700x496
2026-12-03 16:30:16 UTC  CROP  P08 P08_c01.jpg scan_box=260,1318,578,1419 size=700x222
2026-12-03 16:30:16 UTC  CROP  P09 P09_c01.jpg scan_box=1173,1345,1391,1415 size=700x225
2026-12-03 16:30:47 UTC  READINGS  places=5 letters=5 seen_sha256=a63bb21bfcef3b0c7ee0039c656bc8f6c05a8381c9a4ca4ddf052fbf77bbc490
2026-12-03 16:31:34 UTC  CROP  X01 X01_c01.jpg scan_box=755,673,833,728 size=700x494 on=G02
2026-12-03 16:31:59 UTC  APPLY  places=5 changed=5 page_sha256=c282a401d08fb3f36d63bdaba9d529becb0aa32fbce21e75daa106c4f62e8570 answers_sha256=4cfcd0b1ae07f65f555cfa819a64de481140de42afa95ccbfc36bff548ca5532 unknown_commands=0
2026-12-03 16:31:59 UTC  DONE  all conditions hold
2026-12-03 16:50:05 UTC  DONE  all conditions hold
```
