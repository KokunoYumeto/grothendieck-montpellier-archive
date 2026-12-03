# How the run worked: Q157x2_05_157-2_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_05_157-2_023

Page: cote 157-2, scan 23. Written by tools/done.py from out/progress.log, 2026-12-03 18:40:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:38:14 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=20
2026-12-03 18:38:48 UTC  CROP  P03 P03_c01.jpg scan_box=412,328,597,403 size=700x284
2026-12-03 18:38:48 UTC  CROP  P06 P06_c01.jpg scan_box=1195,385,1318,450 size=700x370
2026-12-03 18:38:48 UTC  CROP  P13 P13_c01.jpg scan_box=1494,654,1620,730 size=700x422
2026-12-03 18:38:48 UTC  CROP  P14 P14_c01.jpg scan_box=1037,789,1419,887 size=700x180
2026-12-03 18:38:48 UTC  CROP  P16 P16_c01.jpg scan_box=1222,1214,1322,1275 size=700x427
2026-12-03 18:38:49 UTC  CROP  P19 P19_c01.jpg scan_box=236,1923,307,2022 size=502x700
2026-12-03 18:38:49 UTC  CROP  P20 P20_c01.jpg scan_box=575,2106,860,2336 size=700x565
2026-12-03 18:38:49 UTC  CROP  P20 P20_c02.jpg scan_box=880,2094,1205,2318 size=700x482
2026-12-03 18:38:49 UTC  CROP  P20 P20_c03.jpg scan_box=1199,2077,1602,2323 size=700x427
2026-12-03 18:39:19 UTC  READINGS  places=7 letters=7 seen_sha256=d319fec42114cc2be375b7b916dce61929e705cfd088137922824ec4429f7e49
2026-12-03 18:40:25 UTC  APPLY  places=7 changed=5 page_sha256=1a6909acaed6d9fdd5d51b0c75b323c742fdc4b588eb36359fc5e11a03bb0237 answers_sha256=212b6a3e78e0765a358818f35bb98ffdbe7415e9229b86745a7728c8f1fb04d6 unknown_commands=0
2026-12-03 18:40:25 UTC  DONE  all conditions hold
```
