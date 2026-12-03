# How the run worked: Q157x3_55_157-3_275

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_55_157-3_275

Page: cote 157-3, scan 275. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:08 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=13
2026-12-03 15:55:40 UTC  CROP  P04 P04_c01.jpg scan_box=1017,417,1229,479 size=700x205
2026-12-03 15:55:40 UTC  CROP  P05 P05_c01.jpg scan_box=344,505,575,586 size=700x245
2026-12-03 15:55:41 UTC  CROP  P07 P07_c01.jpg scan_box=616,588,736,660 size=700x420
2026-12-03 15:55:41 UTC  CROP  P08 P08_c01.jpg scan_box=1207,822,1412,889 size=700x229
2026-12-03 15:55:41 UTC  CROP  P10 P10_c01.jpg scan_box=1205,1679,1328,1775 size=700x546
2026-12-03 15:55:41 UTC  CROP  P11 P11_c01.jpg scan_box=402,1841,583,1917 size=700x294
2026-12-03 15:55:42 UTC  CROP  P12 P12_c01.jpg scan_box=220,2140,392,2204 size=700x260
2026-12-03 15:56:37 UTC  READINGS  places=7 letters=7 seen_sha256=e718ebce8df12f8547860b2eae4cb3a435d8e6a411e4f488f1d32bfee2b2784b
2026-12-03 15:57:30 UTC  CROP  X01 X01_c01.jpg scan_box=541,358,621,400 size=700x368 on=G02
2026-12-03 15:58:14 UTC  APPLY  places=7 changed=6 page_sha256=6cc437500bf7c9be48ad527c53d96adb2ca5a288d3ab26160672c6803c234da9 answers_sha256=f30143d861d7304124904ca845fad46a0efa80212622ddf7d5b3e09db939141f unknown_commands=0
2026-12-03 15:58:14 UTC  DONE  all conditions hold
```
