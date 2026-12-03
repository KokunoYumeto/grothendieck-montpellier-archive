# How the run worked: Q157x4_07_157-4_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_07_157-4_035

Page: cote 157-4, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:04 UTC.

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
| SENSE | 2 |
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
2026-12-03 20:42:56 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=9
2026-12-03 20:43:05 UTC  CROP  P03 P03_c01.jpg scan_box=251,634,510,736 size=700x276
2026-12-03 20:43:05 UTC  CROP  P05 P05_c01.jpg scan_box=234,896,590,990 size=700x185
2026-12-03 20:43:05 UTC  CROP  P06 P06_c01.jpg scan_box=477,945,663,1047 size=700x384
2026-12-03 20:43:05 UTC  CROP  P07 P07_c01.jpg scan_box=883,1376,1286,1507 size=700x228
2026-12-03 20:43:05 UTC  CROP  P07 P07_c02.jpg scan_box=1242,1371,1655,1503 size=700x224
2026-12-03 20:43:05 UTC  CROP  P08 P08_c01.jpg scan_box=418,1839,906,2050 size=700x303
2026-12-03 20:43:05 UTC  CROP  P08 P08_c02.jpg scan_box=954,1806,1626,2003 size=700x205
2026-12-03 20:43:05 UTC  CROP  P09 P09_c01.jpg scan_box=549,2267,740,2337 size=700x257
2026-12-03 20:43:05 UTC  CROP  P10 P10_c01.jpg scan_box=23,1794,567,2345 size=691x700 on=page.jpg
2026-12-03 20:43:19 UTC  READINGS  places=7 letters=7 seen_sha256=4081f64076af413fa1350157dff68bfc0127560bc8e5fc886178b13e677b9d0e
2026-12-03 20:43:48 UTC  APPLY  places=7 changed=5 page_sha256=9492018314158ff493008346ff66e8c8792032764251c7a7484c3476a727924c answers_sha256=dd690437ae89a4321fcc6640e9a272f69bdf68ecb0299ba2251b7d09d364a6af unknown_commands=0
2026-12-03 20:43:48 UTC  DONE  all conditions hold
2026-12-03 20:45:04 UTC  DONE  all conditions hold
```
