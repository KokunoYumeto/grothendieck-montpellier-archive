# How the run worked: Q157x4_53_157-4_267

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_53_157-4_267

Page: cote 157-4, scan 267. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:23 UTC.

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
| mine | 5 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:10:22 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=12
2026-12-03 16:11:32 UTC  CROP  P05 P05_c01.jpg scan_box=1285,659,1425,760 size=700x505 on=G02
2026-12-03 16:11:32 UTC  CROP  P08 P08_c01.jpg scan_box=1342,805,1555,886 size=700x266 on=G02
2026-12-03 16:11:33 UTC  CROP  P09 P09_c01.jpg scan_box=973,900,1111,995 size=700x482
2026-12-03 16:11:34 UTC  CROP  P11 P11_c01.jpg scan_box=1468,1239,1587,1315 size=700x447
2026-12-03 16:11:34 UTC  CROP  P12 P12_c01.jpg scan_box=875,1373,1036,1481 size=700x470
2026-12-03 16:12:55 UTC  CROP  X01 X01_c01.jpg scan_box=1391,387,1519,501 size=700x623 on=G01
2026-12-03 16:13:47 UTC  READINGS  places=5 letters=5 seen_sha256=edaa000ed4271f714fb59f1b36244e360dbb34329766c77a2d18a7b92de45363
2026-12-03 16:15:37 UTC  APPLY  places=5 changed=5 page_sha256=ef9c6795851b7fed3bde954975f7d4d957e72f574d375cb47578e5eb9775971b answers_sha256=a5d513c492e08092442cfd83f2595ae0cc23e24a58869958ea7a9d1ede09507d unknown_commands=0
2026-12-03 16:15:37 UTC  DONE  all conditions hold
2026-12-03 16:29:23 UTC  DONE  all conditions hold
```
