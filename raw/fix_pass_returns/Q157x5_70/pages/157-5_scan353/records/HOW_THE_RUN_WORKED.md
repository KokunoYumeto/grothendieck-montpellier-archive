# How the run worked: Q157x5_70_157-5_353

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_70_157-5_353

Page: cote 157-5, scan 353. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:14 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=15
2026-12-03 15:46:19 UTC  CROP  P01 P01_c01.jpg scan_box=368,117,476,207 size=700x583
2026-12-03 15:46:19 UTC  CROP  P02 P02_c01.jpg scan_box=752,112,847,191 size=700x582
2026-12-03 15:46:20 UTC  CROP  P03 P03_c01.jpg scan_box=954,171,1217,264 size=700x248
2026-12-03 15:46:20 UTC  CROP  P05 P05_c01.jpg scan_box=668,372,1003,458 size=700x180
2026-12-03 15:46:21 UTC  CROP  P06 P06_c01.jpg scan_box=552,478,657,584 size=693x700
2026-12-03 15:46:21 UTC  CROP  P09 P09_c01.jpg scan_box=1186,1042,1406,1172 size=700x414
2026-12-03 15:46:22 UTC  CROP  P10 P10_c01.jpg scan_box=257,1342,409,1451 size=700x502
2026-12-03 15:46:22 UTC  CROP  P11 P11_c01.jpg scan_box=929,1390,1031,1462 size=700x494
2026-12-03 15:46:23 UTC  CROP  P13 P13_c01.jpg scan_box=405,1520,547,1621 size=700x498 on=G03
2026-12-03 15:46:23 UTC  CROP  P14 P14_c01.jpg scan_box=896,1638,1494,1761 size=700x144
2026-12-03 15:47:16 UTC  READINGS  places=10 letters=10 seen_sha256=146b7198970c068cbb3f4f67d0d25dd263fc5e5b590ff2e33d62c824a88f2362
2026-12-03 15:48:36 UTC  CROP  P14 P14_c02.jpg scan_box=1319,1636,1545,1732 size=700x297
2026-12-03 15:49:14 UTC  APPLY  places=10 changed=9 page_sha256=f3bfa17cf0a8a610f798691165d2774c59c87f7ba791bc95ed854780c1b151d7 answers_sha256=6350bfa161d8241ab9a816b9e1d1500c8b1a6d9f64fc403542f656b3d3fa5020 unknown_commands=0
2026-12-03 15:49:14 UTC  DONE  all conditions hold
```
