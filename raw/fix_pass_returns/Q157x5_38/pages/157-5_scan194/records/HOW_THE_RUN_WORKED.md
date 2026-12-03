# How the run worked: Q157x5_38_157-5_194

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_38_157-5_194

Page: cote 157-5, scan 194. Written by tools/done.py from out/progress.log, 2026-12-03 16:23:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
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
2026-12-03 16:09:09 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=27
2026-12-03 16:10:11 UTC  CROP  P03 P03_c01.jpg scan_box=1315,302,1467,383 size=700x373
2026-12-03 16:10:12 UTC  CROP  P10 P10_c01.jpg scan_box=810,778,1089,914 size=700x341
2026-12-03 16:10:12 UTC  CROP  P14 P14_c01.jpg scan_box=812,1277,928,1370 size=700x561
2026-12-03 16:10:13 UTC  CROP  P15 P15_c01.jpg scan_box=845,1501,1203,1613 size=700x219 on=G03
2026-12-03 16:10:13 UTC  CROP  P20 P20_c01.jpg scan_box=722,1730,898,1817 size=700x346
2026-12-03 16:10:14 UTC  CROP  P24 P24_c01.jpg scan_box=952,1920,1369,2050 size=700x218
2026-12-03 16:10:14 UTC  CROP  P26 P26_c01.jpg scan_box=538,2254,790,2347 size=700x258
2026-12-03 16:10:15 UTC  CROP  P29 P29_c01.jpg scan_box=16,1804,418,2037 size=700x406 on=G03
2026-12-03 16:10:15 UTC  CROP  P29 P29_c02.jpg scan_box=26,1936,431,2203 size=700x461 on=G03
2026-12-03 16:12:54 UTC  READINGS  places=8 letters=8 seen_sha256=68b9d5bd89d9206a2d7e19569e9615368d608945ad3fe54ae3cfc0e7f7595685
2026-12-03 16:13:32 UTC  CROP  P14 P14_c02.jpg scan_box=469,1259,938,1583 size=700x484
2026-12-03 16:19:27 UTC  CROP  X01 X01_c01.jpg scan_box=1076,386,1609,479 size=700x122 on=G01
2026-12-03 16:20:51 UTC  APPLY  places=8 changed=8 page_sha256=4a89b247fca9c87a1171b557dd40b0cae09723dc86c20a272f402d3635033370 answers_sha256=45f533574b56a54f1910a29e751daeafc7853ea5e8f67719290ed08d90fa1d3a unknown_commands=0
2026-12-03 16:20:51 UTC  DONE  all conditions hold
2026-12-03 16:23:27 UTC  DONE  all conditions hold
```
