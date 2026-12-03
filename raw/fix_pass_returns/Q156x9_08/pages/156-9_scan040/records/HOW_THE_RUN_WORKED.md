# How the run worked: Q156x9_08_156-9_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_08_156-9_040

Page: cote 156-9, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:19 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=13
2026-12-03 15:37:18 UTC  CROP  P01 P01_c01.jpg scan_box=741,89,1017,196 size=700x271
2026-12-03 15:37:18 UTC  CROP  P02 P02_c01.jpg scan_box=274,215,382,301 size=700x557
2026-12-03 15:37:18 UTC  CROP  P03 P03_c01.jpg scan_box=446,268,850,398 size=700x225
2026-12-03 15:37:19 UTC  CROP  P05 P05_c01.jpg scan_box=1043,383,1325,472 size=700x221
2026-12-03 15:37:19 UTC  CROP  P08 P08_c01.jpg scan_box=882,1343,979,1427 size=700x606
2026-12-03 15:37:19 UTC  CROP  P09 P09_c01.jpg scan_box=1109,1425,1341,1512 size=700x262
2026-12-03 15:37:20 UTC  CROP  P11 P11_c01.jpg scan_box=831,1615,944,1717 size=700x632
2026-12-03 15:37:20 UTC  CROP  P12 P12_c01.jpg scan_box=972,1646,1103,1742 size=700x513
2026-12-03 15:38:41 UTC  READINGS  places=8 letters=14 seen_sha256=38ee90c6ee84acd8c51e0cae0d30c5328f852ef6326d54f91e6298f8f7950964
2026-12-03 15:39:27 UTC  CROP  P03 P03_c02.jpg scan_box=560,278,688,478 size=448x700
2026-12-03 15:39:27 UTC  CROP  X01 X01_c01.jpg scan_box=394,593,981,705 size=700x134 on=page.jpg
2026-12-03 15:39:27 UTC  CROP  P08 P08_c02.jpg scan_box=487,1354,592,1432 size=700x520
2026-12-03 15:42:02 UTC  APPLY  places=8 changed=6 page_sha256=19cd67f9b9a478423a14c80861d52d9d5b6883a2f7de4d0c66c5e2c6efffed4a answers_sha256=0043b94284394d0170db8c61f11429d0b0c9afb1171d1257a930652dc3d7abe4 unknown_commands=0
2026-12-03 15:42:02 UTC  DONE  all conditions hold
2026-12-03 16:01:07 UTC  DONE  all conditions hold
```
