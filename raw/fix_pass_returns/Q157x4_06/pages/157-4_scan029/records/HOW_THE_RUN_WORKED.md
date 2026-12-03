# How the run worked: Q157x4_06_157-4_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_06_157-4_029

Page: cote 157-4, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 20:16:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:11:40 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=7
2026-12-03 20:11:48 UTC  CROP  P03 P03_c01.jpg scan_box=459,932,714,1073 size=700x387
2026-12-03 20:11:49 UTC  CROP  P03 P03_c02.jpg scan_box=949,1063,1306,1286 size=700x437
2026-12-03 20:11:49 UTC  CROP  P04 P04_c01.jpg scan_box=1031,1334,1299,1467 size=700x347
2026-12-03 20:11:49 UTC  CROP  P04 P04_c02.jpg scan_box=1366,1562,1608,1706 size=700x417
2026-12-03 20:11:49 UTC  CROP  P05 P05_c01.jpg scan_box=1512,1905,1613,2002 size=700x672 on=G04
2026-12-03 20:11:49 UTC  CROP  P06 P06_c01.jpg scan_box=235,1970,688,2093 size=700x190
2026-12-03 20:11:49 UTC  CROP  P07 P07_c01.jpg scan_box=939,2139,1226,2341 size=700x493
2026-12-03 20:11:49 UTC  CROP  P03 P03_c03.jpg scan_box=187,87,813,295 size=700x233 on=page.jpg
2026-12-03 20:11:49 UTC  CROP  P03 P03_c04.jpg scan_box=785,87,1427,291 size=700x222 on=page.jpg
2026-12-03 20:12:07 UTC  READINGS  places=5 letters=5 seen_sha256=9f6316ce1905e299e583cf7a7884653655d383f1e0b21d9730e1b09947f3811a
2026-12-03 20:12:36 UTC  APPLY  places=5 changed=5 page_sha256=f338bd1c5ff7bf7d3deeb2be64cb787b90a68ad5f2f02e3eae329baf600a48ce answers_sha256=fd9bf57ebb8b10db734170679874be6422126bd4074efbf99a452ea408ecc338 unknown_commands=0
2026-12-03 20:12:36 UTC  DONE  all conditions hold
2026-12-03 20:16:51 UTC  DONE  all conditions hold
```
