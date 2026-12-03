# How the run worked: Q157x5a_09_157-5_573

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_09_157-5_573

Page: cote 157-5, scan 573. Written by tools/done.py from out/progress.log, 2026-12-03 18:25:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:21:07 UTC  PLACES  places=4 pictures=6 his=0 placed_by_map=14
2026-12-03 18:22:11 UTC  CROP  P02 P02_c01.jpg scan_box=720,184,816,278 size=700x685
2026-12-03 18:22:11 UTC  CROP  P02 P02_c02.jpg scan_box=911,187,1236,357 size=700x366
2026-12-03 18:22:12 UTC  CROP  P04 P04_c01.jpg scan_box=1346,468,1491,562 size=700x454
2026-12-03 18:22:12 UTC  CROP  P12 P12_c01.jpg scan_box=932,1624,1174,1743 size=700x344
2026-12-03 18:22:13 UTC  CROP  P15 P15_c01.jpg scan_box=15,885,571,1540 size=594x700 on=page.jpg
2026-12-03 18:24:07 UTC  READINGS  places=4 letters=4 seen_sha256=4a4b69a563501cb9ec2534e1b38c0588c9f0c7b56be5ee1a4302b26943cf2fc5
2026-12-03 18:24:55 UTC  CROP  P04 P04_c02.jpg scan_box=1214,383,1357,558 size=572x700
2026-12-03 18:25:43 UTC  APPLY  places=4 changed=2 page_sha256=4564ea1dc9812d755bc432afb2ea458d03c01780416147a1ea348d322dbe3ace answers_sha256=f15aef512472c001a70d0391f6fcc874f84aeb1b59de77bb49ae73c96251cad4 unknown_commands=0
2026-12-03 18:25:43 UTC  DONE  all conditions hold
```
