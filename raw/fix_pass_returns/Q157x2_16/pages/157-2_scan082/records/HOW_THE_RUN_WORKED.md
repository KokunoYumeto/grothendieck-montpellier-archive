# How the run worked: Q157x2_16_157-2_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_16_157-2_082

Page: cote 157-2, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:55 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=16
2026-12-03 16:00:16 UTC  CROP  P02 P02_c01.jpg scan_box=1461,69,1630,141 size=700x298
2026-12-03 16:00:16 UTC  CROP  P04 P04_c01.jpg scan_box=247,282,411,362 size=700x341
2026-12-03 16:00:17 UTC  CROP  P05 P05_c01.jpg scan_box=793,732,896,814 size=700x557
2026-12-03 16:00:17 UTC  CROP  P06 P06_c01.jpg scan_box=485,1165,825,1292 size=700x261
2026-12-03 16:00:17 UTC  CROP  P06 P06_c02.jpg scan_box=1169,1131,1562,1237 size=700x189
2026-12-03 16:00:17 UTC  CROP  P07 P07_c01.jpg scan_box=473,1331,621,1416 size=700x402
2026-12-03 16:00:17 UTC  CROP  P09 P09_c01.jpg scan_box=980,1312,1489,1435 size=700x169
2026-12-03 16:00:18 UTC  CROP  P10 P10_c01.jpg scan_box=1535,1331,1668,1430 size=700x521
2026-12-03 16:00:18 UTC  CROP  P12 P12_c01.jpg scan_box=271,1753,612,1860 size=700x220
2026-12-03 16:00:18 UTC  CROP  P13 P13_c01.jpg scan_box=639,1862,955,1975 size=700x250
2026-12-03 16:00:18 UTC  CROP  P14 P14_c01.jpg scan_box=619,1940,1353,2041 size=700x96
2026-12-03 16:00:18 UTC  CROP  P15 P15_c01.jpg scan_box=974,2171,1311,2259 size=700x183
2026-12-03 16:00:19 UTC  CROP  P16 P16_c01.jpg scan_box=1180,2178,1637,2312 size=700x205
2026-12-03 16:01:52 UTC  CROP  P09 P09_c02.jpg scan_box=989,1329,1273,1396 size=700x165
2026-12-03 16:01:52 UTC  CROP  P16 P16_c02.jpg scan_box=1305,2221,1625,2296 size=700x164
2026-12-03 16:02:58 UTC  READINGS  places=12 letters=12 seen_sha256=705ad827cb965053f89eb9fbba77ffb2a104ecb51a85f6eb25016dd586c7a206
2026-12-03 16:07:30 UTC  APPLY  places=12 changed=11 page_sha256=d8202eb0bbd83947796546595f16ab43526df80c85971a2e80909b9e99a59198 answers_sha256=e71453328873485b336bc0473537900f2a478829e3d0608e80903fb65c66d79c unknown_commands=0
2026-12-03 16:07:30 UTC  DONE  all conditions hold
2026-12-03 16:08:07 UTC  DONE  all conditions hold
```
