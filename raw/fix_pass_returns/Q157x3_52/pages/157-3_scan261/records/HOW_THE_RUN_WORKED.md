# How the run worked: Q157x3_52_157-3_261

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_52_157-3_261

Page: cote 157-3, scan 261. Written by tools/done.py from out/progress.log, 2026-12-03 18:29:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:25:01 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=20
2026-12-03 18:25:38 UTC  CROP  P01 P01_c01.jpg scan_box=677,48,776,131 size=700x587
2026-12-03 18:25:39 UTC  CROP  P02 P02_c01.jpg scan_box=1292,182,1382,265 size=700x646
2026-12-03 18:25:39 UTC  CROP  P02 P02_c02.jpg scan_box=1478,185,1599,278 size=700x538
2026-12-03 18:25:39 UTC  CROP  P03 P03_c01.jpg scan_box=825,353,938,452 size=700x613
2026-12-03 18:25:39 UTC  CROP  P05 P05_c01.jpg scan_box=1168,484,1313,569 size=700x410 on=G01
2026-12-03 18:25:39 UTC  CROP  P06 P06_c01.jpg scan_box=407,731,558,870 size=700x644
2026-12-03 18:25:39 UTC  CROP  P06 P06_c02.jpg scan_box=1382,678,1484,773 size=700x652
2026-12-03 18:25:40 UTC  CROP  P07 P07_c01.jpg scan_box=797,950,931,1038 size=700x460
2026-12-03 18:25:40 UTC  CROP  P09 P09_c01.jpg scan_box=265,1292,395,1401 size=700x587
2026-12-03 18:25:40 UTC  CROP  P13 P13_c01.jpg scan_box=888,1342,982,1419 size=700x573
2026-12-03 18:25:40 UTC  CROP  P20 P20_c01.jpg scan_box=270,2150,487,2265 size=700x371
2026-12-03 18:26:42 UTC  READINGS  places=8 letters=8 seen_sha256=b2ff99c14f9c0a8729de2706b28f9a695786bceeeaeb4d08c501b3dfa3ddd3e3
2026-12-03 18:28:44 UTC  APPLY  places=8 changed=6 page_sha256=1dbe09736655a4a64139b79d3b5fc654a9ee98fa012c9eb92338ee8c62de78ad answers_sha256=d7efe8dadbd75df2d55e5d93c4f5f0d80da707a5a39858e9421a04635e7849aa unknown_commands=0
2026-12-03 18:28:45 UTC  DONE  all conditions hold
2026-12-03 18:29:21 UTC  DONE  all conditions hold
```
