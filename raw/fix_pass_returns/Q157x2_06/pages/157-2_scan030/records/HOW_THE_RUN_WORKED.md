# How the run worked: Q157x2_06_157-2_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_06_157-2_030

Page: cote 157-2, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 16:19:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:01:37 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=16
2026-12-03 16:03:08 UTC  CROP  P02 P02_c01.jpg scan_box=260,325,358,411 size=700x614
2026-12-03 16:03:08 UTC  CROP  P03 P03_c01.jpg scan_box=382,340,471,408 size=700x535
2026-12-03 16:03:08 UTC  CROP  P04 P04_c01.jpg scan_box=1025,651,1235,726 size=700x250
2026-12-03 16:03:08 UTC  CROP  P05 P05_c01.jpg scan_box=724,1015,821,1087 size=700x520
2026-12-03 16:03:09 UTC  CROP  P06 P06_c01.jpg scan_box=584,1167,679,1247 size=700x589
2026-12-03 16:03:09 UTC  CROP  P07 P07_c01.jpg scan_box=643,1311,850,1445 size=700x453
2026-12-03 16:03:09 UTC  CROP  P08 P08_c01.jpg scan_box=240,1462,453,1527 size=700x214
2026-12-03 16:03:09 UTC  CROP  P09 P09_c01.jpg scan_box=699,1529,894,1614 size=700x305
2026-12-03 16:03:09 UTC  CROP  P10 P10_c01.jpg scan_box=1013,1529,1154,1604 size=700x372
2026-12-03 16:03:09 UTC  CROP  P11 P11_c01.jpg scan_box=527,1651,717,1758 size=700x394
2026-12-03 16:03:10 UTC  CROP  P15 P15_c01.jpg scan_box=800,1850,930,1942 size=700x495
2026-12-03 16:04:15 UTC  READINGS  places=11 letters=11 seen_sha256=e23e2e922fd78cc7935cd9c95bafda0af9087c3016081b1ed44eb16fed7cf458
2026-12-03 16:05:14 UTC  CROP  X01 X01_c01.jpg scan_box=1329,1613,1518,1694 size=700x300 on=G05
2026-12-03 16:05:15 UTC  CROP  X02 X02_c01.jpg scan_box=1339,560,1591,650 size=700x250 on=G02
2026-12-03 16:06:06 UTC  APPLY  places=11 changed=12 page_sha256=150a4dde294aaf484e54b817f9939db563b8727cabede51f0cbd8f297150eba6 answers_sha256=a8b96d6fc8512df688e7a253eea5c5e768f739164bcc1d8b7e51d20d40c02da7 unknown_commands=0
2026-12-03 16:06:07 UTC  DONE  all conditions hold
2026-12-03 16:19:25 UTC  DONE  all conditions hold
```
