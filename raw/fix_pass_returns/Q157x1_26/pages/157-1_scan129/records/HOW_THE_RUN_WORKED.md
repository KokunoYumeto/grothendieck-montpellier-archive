# How the run worked: Q157x1_26_157-1_129

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_26_157-1_129

Page: cote 157-1, scan 129. Written by tools/done.py from out/progress.log, 2026-12-03 14:57:36 UTC.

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
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:52:47 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=76
2026-12-03 14:54:40 UTC  CROP  P15 P15_c01.jpg scan_box=961,1737,994,1885 size=156x700 on=M01
2026-12-03 14:54:40 UTC  CROP  P35 P35_c01.jpg scan_box=1233,1258,1290,1506 size=161x700 on=page.jpg
2026-12-03 14:54:40 UTC  CROP  P76 P76_c01.jpg scan_box=1272,129,1412,251 size=700x610 on=G01
2026-12-03 14:54:41 UTC  CROP  P77 P77_c01.jpg scan_box=1530,2264,1627,2332 size=700x491 on=G03
2026-12-03 14:55:29 UTC  CROP  P15 P15_c02.jpg scan_box=837,1731,868,1840 size=199x700 on=M01
2026-12-03 14:55:47 UTC  READINGS  places=4 letters=4 seen_sha256=139068b8831b40f2fce8c8c142538265410c80ce5982256cc190111fc235c32e
2026-12-03 14:56:22 UTC  CROP  P77 P77_c02.jpg scan_box=15,1238,96,1386 size=383x700 on=page.jpg
2026-12-03 14:57:35 UTC  APPLY  places=4 changed=3 page_sha256=ada82c4f271cd7d7aadbd2f5689db76a1b40d73fcc25a09ba6c7588128349bb4 answers_sha256=1a663425b8b71a757eef6c073346995d88f22efe534309d0519423ce60a0bc9e unknown_commands=0
2026-12-03 14:57:36 UTC  DONE  all conditions hold
```
