# How the run worked: Q157x5a_02_157-5_536

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_02_157-5_536

Page: cote 157-5, scan 536. Written by tools/done.py from out/progress.log, 2026-12-03 18:20:34 UTC.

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
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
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
2026-12-03 18:17:58 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=23
2026-12-03 18:18:36 UTC  CROP  P03 P03_c01.jpg scan_box=577,612,944,904 size=700x557 on=G01
2026-12-03 18:18:36 UTC  CROP  P06 P06_c01.jpg scan_box=781,955,1171,1086 size=700x235
2026-12-03 18:18:36 UTC  CROP  P09 P09_c01.jpg scan_box=588,1459,947,1569 size=700x214
2026-12-03 18:18:37 UTC  CROP  P12 P12_c01.jpg scan_box=1156,1595,1398,1701 size=700x307
2026-12-03 18:18:37 UTC  CROP  P16 P16_c01.jpg scan_box=1443,1961,1650,2066 size=700x355
2026-12-03 18:18:37 UTC  CROP  P19 P19_c01.jpg scan_box=998,2177,1214,2262 size=700x275
2026-12-03 18:18:37 UTC  CROP  P21 P21_c01.jpg scan_box=510,2261,726,2343 size=700x266
2026-12-03 18:18:37 UTC  CROP  P02 P02_c01.jpg scan_box=753,341,1082,497 size=700x332 on=G01
2026-12-03 18:18:37 UTC  CROP  P01 P01_c01.jpg scan_box=841,178,988,321 size=700x681 on=G01
2026-12-03 18:19:15 UTC  READINGS  places=7 letters=7 seen_sha256=3fc0efdfe3aad03228e0c49466e07d17110c363ca7a22278940f53169f79c41b
2026-12-03 18:20:34 UTC  APPLY  places=7 changed=6 page_sha256=c6034ef5e2ca94af250188e08b86fd0a7aab1376e20a540d13717d07ee15d339 answers_sha256=3e86918d3d2eb83c5b0c3f5bbbb91d357f3e7eb671bd0fd580239e14f1d9fd36 unknown_commands=0
2026-12-03 18:20:34 UTC  DONE  all conditions hold
```
