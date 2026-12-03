# How the run worked: Q157x4_09_157-4_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_09_157-4_044

Page: cote 157-4, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 16:15:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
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
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:09:12 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=18
2026-12-03 16:10:16 UTC  CROP  P03 P03_c01.jpg scan_box=1389,398,1523,498 size=700x522
2026-12-03 16:10:16 UTC  CROP  P05 P05_c01.jpg scan_box=812,722,1059,817 size=700x269
2026-12-03 16:10:16 UTC  CROP  P11 P11_c01.jpg scan_box=1265,1123,1414,1219 size=700x451
2026-12-03 16:10:16 UTC  CROP  P12 P12_c01.jpg scan_box=499,1225,619,1327 size=700x595
2026-12-03 16:10:16 UTC  CROP  P14 P14_c01.jpg scan_box=412,1370,613,1469 size=700x345
2026-12-03 16:10:16 UTC  CROP  P15 P15_c01.jpg scan_box=1252,1422,1520,1546 size=700x324
2026-12-03 16:10:17 UTC  CROP  P16 P16_c01.jpg scan_box=1088,1622,1350,1749 size=700x339
2026-12-03 16:10:17 UTC  CROP  P16 P16_c02.jpg scan_box=562,1752,995,1858 size=700x171
2026-12-03 16:10:17 UTC  CROP  P17 P17_c01.jpg scan_box=685,1975,1153,2085 size=700x165
2026-12-03 16:10:17 UTC  CROP  X01 X01_c01.jpg scan_box=1117,1222,1246,1333 size=700x602 on=G03
2026-12-03 16:11:49 UTC  READINGS  places=8 letters=8 seen_sha256=8dc1279d2cdc8bfe41aeb7883062e69e44424d219aa71466427bcbb4e5ecfd96
2026-12-03 16:15:10 UTC  APPLY  places=8 changed=6 page_sha256=7e39cb26c9370c980ddbb4df560b2babf8d6a28511546a2f95f0cece4ffc4b2e answers_sha256=c15b331dc12ae0eac30a7e43121b121fcdc234ef43a87eedcc3fa2bc314817b1 unknown_commands=0
2026-12-03 16:15:10 UTC  DONE  all conditions hold
```
