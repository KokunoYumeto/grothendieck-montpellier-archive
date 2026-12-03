# How the run worked: Q157x2_69_157-2_343

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_69_157-2_343

Page: cote 157-2, scan 343. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:13 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=13
2026-12-03 15:26:17 UTC  CROP  P03 P03_c01.jpg scan_box=812,841,991,956 size=700x450
2026-12-03 15:26:17 UTC  CROP  P04 P04_c01.jpg scan_box=1402,838,1624,937 size=700x312
2026-12-03 15:26:18 UTC  CROP  P09 P09_c01.jpg scan_box=1378,1350,1634,1470 size=700x328
2026-12-03 15:26:18 UTC  CROP  P10 P10_c01.jpg scan_box=630,1484,824,1609 size=700x451
2026-12-03 15:26:18 UTC  CROP  P11 P11_c01.jpg scan_box=1145,1821,1337,1915 size=700x343
2026-12-03 15:26:18 UTC  CROP  P12 P12_c01.jpg scan_box=228,1985,419,2073 size=700x323
2026-12-03 15:26:47 UTC  CROP  P10 P10_c02.jpg scan_box=626,1445,709,1514 size=700x582
2026-12-03 15:27:26 UTC  READINGS  places=6 letters=6 seen_sha256=2b54440a3dca5378c5bb50501fdc5e7e4e23324aaf855303d0077365788e80ba
2026-12-03 15:29:22 UTC  APPLY  places=6 changed=6 page_sha256=280cacc4976877fcf3538e43d5341b92fd5ed9ecde5769ae064ed71d2eec3ed7 answers_sha256=375b6340c5d837f90d03c278a9ca6eb32f708eb8feb0ae03d1bdd807695a0339 unknown_commands=0
2026-12-03 15:29:22 UTC  DONE  all conditions hold
```
