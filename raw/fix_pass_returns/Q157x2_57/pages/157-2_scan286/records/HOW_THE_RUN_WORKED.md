# How the run worked: Q157x2_57_157-2_286

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_57_157-2_286

Page: cote 157-2, scan 286. Written by tools/done.py from out/progress.log, 2026-12-03 20:46:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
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
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:43:11 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=14
2026-12-03 20:43:19 UTC  CROP  P02 P02_c01.jpg scan_box=1483,72,1651,166 size=700x392
2026-12-03 20:43:20 UTC  CROP  P03 P03_c01.jpg scan_box=260,269,671,369 size=700x170
2026-12-03 20:43:20 UTC  CROP  P06 P06_c01.jpg scan_box=571,915,849,1031 size=700x292
2026-12-03 20:43:20 UTC  CROP  P07 P07_c01.jpg scan_box=932,957,1184,1082 size=700x347
2026-12-03 20:43:20 UTC  CROP  P12 P12_c01.jpg scan_box=523,2005,889,2131 size=700x241
2026-12-03 20:43:20 UTC  CROP  P12 P12_c02.jpg scan_box=890,1980,1276,2088 size=700x196
2026-12-03 20:43:20 UTC  CROP  P12 P12_c03.jpg scan_box=1257,1976,1463,2125 size=700x506
2026-12-03 20:43:20 UTC  CROP  P12 P12_c04.jpg scan_box=1289,2115,1429,2206 size=700x455
2026-12-03 20:43:20 UTC  CROP  P13 P13_c01.jpg scan_box=365,2187,450,2266 size=700x651
2026-12-03 20:43:20 UTC  CROP  P14 P14_c01.jpg scan_box=538,2187,900,2294 size=700x207
2026-12-03 20:43:35 UTC  READINGS  places=7 letters=7 seen_sha256=c941d38a889469a2fbc09d336c43f64c3d3dd7012a160a125d2d51120e756834
2026-12-03 20:44:00 UTC  APPLY  places=7 changed=6 page_sha256=761032e0e887ffd9d172acaad0ce3345d1c352de410de3844980772662567810 answers_sha256=aa0930eba3785f04abcf7231c56585840fd6a7082a6a9132de6534b1a797e99f unknown_commands=0
2026-12-03 20:44:00 UTC  DONE  all conditions hold
2026-12-03 20:46:38 UTC  DONE  all conditions hold
```
