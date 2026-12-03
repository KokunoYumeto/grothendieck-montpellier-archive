# How the run worked: Q156x9_27_156-9_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_27_156-9_140

Page: cote 156-9, scan 140. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:46 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 15:19:59 UTC  CROP  P01 P01_c01.jpg scan_box=1200,188,1311,308 size=648x700
2026-12-03 15:20:00 UTC  CROP  P01 P01_c02.jpg scan_box=690,289,801,385 size=700x605
2026-12-03 15:20:00 UTC  CROP  P01 P01_c03.jpg scan_box=836,587,931,676 size=700x656
2026-12-03 15:21:09 UTC  READINGS  places=1 letters=2 seen_sha256=37972848f94b810ffdcf0405874a7919e29d28010a13d01239183cd73deb8637
2026-12-03 15:23:39 UTC  APPLY  places=1 changed=1 page_sha256=180a02013c68815b8dcab22bbad47ea5440450cc98adb0e9c8384e5b0581ede9 answers_sha256=220f86baf6570f5f9ce41fdeb4036a70b8233f2fec46967610d400003aa73a7d unknown_commands=0
2026-12-03 15:23:39 UTC  DONE  all conditions hold
2026-12-03 15:25:59 UTC  DONE  all conditions hold
2026-12-03 15:37:55 UTC  DONE  all conditions hold
```
