# How the run worked: Q157x4_57_157-4_286

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_57_157-4_286

Page: cote 157-4, scan 286. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:00 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=18
2026-12-03 15:59:28 UTC  CROP  P01 P01_c01.jpg scan_box=216,111,292,178 size=700x617
2026-12-03 15:59:28 UTC  CROP  P05 P05_c01.jpg scan_box=544,1132,855,1249 size=700x263
2026-12-03 15:59:28 UTC  CROP  P05 P05_c02.jpg scan_box=963,1098,1077,1214 size=688x700
2026-12-03 15:59:29 UTC  CROP  P07 P07_c01.jpg scan_box=255,1407,460,1501 size=700x321
2026-12-03 15:59:29 UTC  CROP  P09 P09_c01.jpg scan_box=1478,1339,1675,1427 size=700x313
2026-12-03 15:59:29 UTC  CROP  P15 P15_c01.jpg scan_box=1422,1800,1567,1889 size=700x430
2026-12-03 16:00:08 UTC  CROP  P09 P09_c02.jpg scan_box=1081,410,1328,500 size=700x255 on=G01
2026-12-03 16:00:23 UTC  READINGS  places=5 letters=5 seen_sha256=b83137ad8c7382d3c8e20d8f3c0abe04c1a625ad325f37da2b124bc09f9badd7
2026-12-03 16:02:29 UTC  APPLY  places=5 changed=2 page_sha256=93699143103a1b85e8e391f407282c089c8eb3989289e6379afa817f0cb4b487 answers_sha256=4b41b108b9482204f251b020290b286ddb86fc5b9c648e776ca6779c03239d51 unknown_commands=0
2026-12-03 16:02:30 UTC  DONE  all conditions hold
```
