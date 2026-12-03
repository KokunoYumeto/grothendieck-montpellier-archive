# How the run worked: Q157x5_67_157-5_339

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_67_157-5_339

Page: cote 157-5, scan 339. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:25:32 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=11
2026-12-03 16:26:18 UTC  CROP  P01 P01_c01.jpg scan_box=926,467,1054,543 size=700x416
2026-12-03 16:26:18 UTC  CROP  P02 P02_c01.jpg scan_box=758,702,941,823 size=700x463
2026-12-03 16:26:18 UTC  CROP  P03 P03_c01.jpg scan_box=705,803,920,974 size=700x557
2026-12-03 16:26:18 UTC  CROP  P07 P07_c01.jpg scan_box=705,1648,1116,1751 size=700x175
2026-12-03 16:26:19 UTC  CROP  P08 P08_c01.jpg scan_box=858,1760,964,1855 size=700x627
2026-12-03 16:26:19 UTC  CROP  P09 P09_c01.jpg scan_box=941,1724,1145,1851 size=700x436
2026-12-03 16:26:19 UTC  CROP  P10 P10_c01.jpg scan_box=719,1983,1036,2116 size=700x294
2026-12-03 16:26:19 UTC  CROP  P10 P10_c02.jpg scan_box=1040,1995,1306,2104 size=700x287
2026-12-03 16:26:19 UTC  CROP  P11 P11_c01.jpg scan_box=920,2180,1063,2277 size=700x475
2026-12-03 16:26:20 UTC  CROP  P11 P11_c02.jpg scan_box=1057,2215,1234,2315 size=700x395
2026-12-03 16:26:20 UTC  CROP  P12 P12_c01.jpg scan_box=1347,1857,1674,2137 size=700x599 on=page.jpg
2026-12-03 16:28:04 UTC  READINGS  places=9 letters=9 seen_sha256=6c56e68f80e695fe41a2bce322fd86c2b71ecffd191d424e151a1eb7a4c34667
2026-12-03 16:29:24 UTC  CROP  P02 P02_c02.jpg scan_box=722,699,805,783 size=692x700
2026-12-03 16:30:47 UTC  APPLY  places=9 changed=8 page_sha256=b8038b4710b35b200cfc0949db1bb0426e3cd747d3e8b68a1e77c70d1b1ced64 answers_sha256=3512eb68dfb3bac6508b6491f60415e2397ad586929a5ddb2768387724e766c5 unknown_commands=0
2026-12-03 16:30:47 UTC  DONE  all conditions hold
2026-12-03 16:31:08 UTC  DONE  all conditions hold
```
