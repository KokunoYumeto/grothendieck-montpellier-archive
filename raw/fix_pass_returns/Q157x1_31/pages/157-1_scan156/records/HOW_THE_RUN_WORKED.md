# How the run worked: Q157x1_31_157-1_156

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_31_157-1_156

Page: cote 157-1, scan 156. Written by tools/done.py from out/progress.log, 2026-12-03 15:16:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:03 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=33
2026-12-03 15:11:01 UTC  CROP  P02 P02_c01.jpg scan_box=838,191,1102,274 size=700x220
2026-12-03 15:11:01 UTC  CROP  P03 P03_c01.jpg scan_box=797,325,929,408 size=700x440
2026-12-03 15:11:02 UTC  CROP  P05 P05_c01.jpg scan_box=335,424,466,510 size=700x460
2026-12-03 15:11:03 UTC  CROP  P08 P08_c01.jpg scan_box=231,505,342,591 size=700x542
2026-12-03 15:11:03 UTC  CROP  P14 P14_c01.jpg scan_box=222,735,380,831 size=700x425
2026-12-03 15:11:04 UTC  CROP  P19 P19_c01.jpg scan_box=237,876,850,1027 size=700x172
2026-12-03 15:11:04 UTC  CROP  P20 P20_c01.jpg scan_box=235,1011,319,1105 size=626x700
2026-12-03 15:11:05 UTC  CROP  P22 P22_c01.jpg scan_box=1036,892,1218,1047 size=700x596
2026-12-03 15:11:05 UTC  CROP  P24 P24_c01.jpg scan_box=456,1009,633,1138 size=700x510
2026-12-03 15:11:06 UTC  CROP  P26 P26_c01.jpg scan_box=326,1231,489,1339 size=700x464
2026-12-03 15:11:06 UTC  CROP  P29 P29_c01.jpg scan_box=242,1414,339,1516 size=666x700
2026-12-03 15:11:07 UTC  CROP  P31 P31_c01.jpg scan_box=247,1982,623,2109 size=700x236
2026-12-03 15:11:52 UTC  CROP  P26 P26_c02.jpg scan_box=347,1257,510,1385 size=700x550 on=G03
2026-12-03 15:12:40 UTC  READINGS  places=12 letters=12 seen_sha256=c24553d8e977f5247da3ddde7183198b4797f2d6922997e150ba45b3da714e79
2026-12-03 15:14:21 UTC  CROP  X01 X01_c01.jpg scan_box=672,2272,799,2355 size=700x457 on=G04
2026-12-03 15:16:21 UTC  APPLY  places=12 changed=8 page_sha256=9bcc27f9059a8732ac401b8cf7e273b897502969963b03cd55764eb1355ca3b0 answers_sha256=d702000122a76843557e8e826092854a8f6c3572d17a9ef3bde15895d206f1de unknown_commands=0
2026-12-03 15:16:22 UTC  DONE  all conditions hold
```
