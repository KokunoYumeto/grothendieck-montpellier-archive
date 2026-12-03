# How the run worked: Q157x4_61_157-4_306

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_61_157-4_306

Page: cote 157-4, scan 306. Written by tools/done.py from out/progress.log, 2026-12-03 18:42:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:32:08 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=13
2026-12-03 18:32:34 UTC  CROP  P03 P03_c01.jpg scan_box=1059,306,1162,373 size=700x455
2026-12-03 18:32:34 UTC  CROP  P05 P05_c01.jpg scan_box=1464,789,1657,873 size=700x305
2026-12-03 18:32:35 UTC  CROP  P08 P08_c01.jpg scan_box=593,1609,950,1700 size=700x178
2026-12-03 18:32:35 UTC  CROP  P08 P08_c02.jpg scan_box=951,1416,1242,1519 size=700x248
2026-12-03 18:32:35 UTC  CROP  P09 P09_c01.jpg scan_box=642,1914,795,1987 size=700x334
2026-12-03 18:32:35 UTC  CROP  P10 P10_c01.jpg scan_box=1244,1882,1362,1983 size=700x599
2026-12-03 18:32:35 UTC  CROP  P11 P11_c01.jpg scan_box=568,2089,696,2201 size=700x612
2026-12-03 18:32:35 UTC  CROP  P11 P11_c02.jpg scan_box=831,2058,935,2168 size=662x700
2026-12-03 18:33:13 UTC  READINGS  places=6 letters=6 seen_sha256=baef97c230deb63931f211880adc2520a6d4a4d5311804d4f34b7dac09ce4376
2026-12-03 18:33:30 UTC  CROP  P08 P08_c03.jpg scan_box=1445,1650,1510,1716 size=689x700
2026-12-03 18:34:48 UTC  APPLY  places=6 changed=5 page_sha256=93475facc54e72c87baa24b355fa09395c1ab35937e1dd7fe439ecbd016a0dfb answers_sha256=c19304e845e0dd9fb7d5c056b374cdc8d2dae84384c08919d65151cf7ca415fe unknown_commands=0
2026-12-03 18:34:48 UTC  DONE  all conditions hold
2026-12-03 18:42:24 UTC  DONE  all conditions hold
```
