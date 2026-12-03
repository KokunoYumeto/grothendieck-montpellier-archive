# How the run worked: Q157x3_09_157-3_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_09_157-3_044

Page: cote 157-3, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 20:13:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:10:11 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=14
2026-12-03 20:10:21 UTC  CROP  P02 P02_c01.jpg scan_box=1031,984,1466,1105 size=700x195
2026-12-03 20:10:21 UTC  CROP  P03 P03_c01.jpg scan_box=299,1042,891,1385 size=700x406
2026-12-03 20:10:21 UTC  CROP  P03 P03_c02.jpg scan_box=855,1041,1650,1357 size=700x278
2026-12-03 20:10:21 UTC  CROP  P05 P05_c01.jpg scan_box=49,899,311,1622 size=254x700
2026-12-03 20:10:21 UTC  CROP  P06 P06_c01.jpg scan_box=623,1468,829,1583 size=700x391
2026-12-03 20:10:21 UTC  CROP  P07 P07_c01.jpg scan_box=907,1390,1249,1647 size=700x526
2026-12-03 20:10:22 UTC  CROP  P12 P12_c01.jpg scan_box=297,2016,608,2138 size=700x275
2026-12-03 20:10:22 UTC  CROP  P12 P12_c02.jpg scan_box=646,1966,1240,2089 size=700x145
2026-12-03 20:10:22 UTC  CROP  P14 P14_c01.jpg scan_box=1317,2137,1588,2256 size=700x307
2026-12-03 20:10:45 UTC  READINGS  places=6 letters=6 seen_sha256=95bd5654b5659c54884cb23e5b52e01f3db49f4fce0cb5a095978fff2737a03e
2026-12-03 20:10:53 UTC  CROP  X01 X01_c01.jpg scan_box=1300,1014,1615,1176 size=700x360 on=G02
2026-12-03 20:11:19 UTC  APPLY  places=6 changed=6 page_sha256=d3266922345829de4df6c89310a7f43605468fe05dc2f981d19a53694d9b7b78 answers_sha256=cec7beb6c688fefce6cb64fa307e77f3921222ab0ed1da82db80d03096521f58 unknown_commands=0
2026-12-03 20:11:19 UTC  DONE  all conditions hold
2026-12-03 20:13:59 UTC  DONE  all conditions hold
```
