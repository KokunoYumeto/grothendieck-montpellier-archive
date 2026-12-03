# How the run worked: Q157x4_07_157-4_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_07_157-4_033

Page: cote 157-4, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:41:12 UTC  PLACES  places=3 pictures=11 his=0 placed_by_map=44
2026-12-03 20:41:21 UTC  CROP  P17 P17_c01.jpg scan_box=697,1049,831,1092 size=700x225
2026-12-03 20:41:22 UTC  CROP  P42 P42_c01.jpg scan_box=1116,1974,1291,2018 size=700x176
2026-12-03 20:41:22 UTC  CROP  P43 P43_c01.jpg scan_box=1143,2014,1312,2050 size=700x149
2026-12-03 20:41:22 UTC  CROP  X01 X01_c01.jpg scan_box=982,1348,1262,1384 size=700x90 on=G08
2026-12-03 20:41:22 UTC  CROP  X02 X02_c01.jpg scan_box=167,340,1519,420 size=700x41 on=page.jpg
2026-12-03 20:41:27 UTC  READINGS  places=3 letters=3 seen_sha256=db5d8643c5926b84ff22f3e749e83681b4c9b30143daead3800d899e8c23b302
2026-12-03 20:41:40 UTC  APPLY  places=3 changed=3 page_sha256=208c69971567fd43cf766121acaa7fa8c79b290936f172ef3d796d57932c98bd answers_sha256=d70cb655313bc261e10df45a7d5c5f3f4da17d0c5c01b2ab236988e81bc4609e unknown_commands=0
2026-12-03 20:41:41 UTC  DONE  all conditions hold
2026-12-03 20:45:04 UTC  DONE  all conditions hold
```
