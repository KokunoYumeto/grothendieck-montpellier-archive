# How the run worked: Q25_34_25_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_34_25_165

Page: cote 25, scan 165. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P16 (none (G07 x1.00)).

## The log

```
2026-12-03 15:20:09 UTC  PLACES  places=12 pictures=8 his=0 placed_by_map=24
2026-12-03 15:20:43 UTC  CROP  P01 P01_c01.jpg scan_box=469,163,659,233 size=700x258
2026-12-03 15:20:44 UTC  CROP  P03 P03_c01.jpg scan_box=385,312,550,368 size=700x238
2026-12-03 15:20:44 UTC  CROP  P04 P04_c01.jpg scan_box=1258,318,1350,370 size=700x396
2026-12-03 15:20:44 UTC  CROP  P06 P06_c01.jpg scan_box=482,528,589,584 size=700x366
2026-12-03 15:20:44 UTC  CROP  P08 P08_c01.jpg scan_box=1387,671,1653,734 size=700x166
2026-12-03 15:20:45 UTC  CROP  P12 P12_c01.jpg scan_box=565,1167,657,1231 size=700x487
2026-12-03 15:20:45 UTC  CROP  P15 P15_c01.jpg scan_box=360,1239,564,1294 size=700x189
2026-12-03 15:20:45 UTC  CROP  P17 P17_c01.jpg scan_box=761,1317,822,1373 size=700x643
2026-12-03 15:20:45 UTC  CROP  P18 P18_c01.jpg scan_box=830,1310,896,1368 size=700x615
2026-12-03 15:20:46 UTC  CROP  P19 P19_c01.jpg scan_box=319,1377,480,1439 size=700x270
2026-12-03 15:20:46 UTC  CROP  P20 P20_c01.jpg scan_box=1365,1390,1640,1446 size=700x143
2026-12-03 15:20:46 UTC  CROP  P21 P21_c01.jpg scan_box=183,1445,344,1512 size=700x291
2026-12-03 15:22:05 UTC  READINGS  places=12 letters=12 seen_sha256=1a94b6339d8cee616e088e257b1384f913b372c1fd962516ba3c3bc4cf00f0ea
2026-12-03 15:22:43 UTC  CROP  P04 P04_c02.jpg scan_box=1333,308,1585,373 size=700x181 on=G02
2026-12-03 15:22:43 UTC  CROP  P14 P14_c01.jpg scan_box=1077,1164,1333,1234 size=700x191 on=G06
2026-12-03 15:23:33 UTC  APPLY  places=12 changed=12 page_sha256=ea0088783ddb85cfbfd77116c5f85d46e9404164bb1d9990e0131ce2e70e48a4 answers_sha256=007983f9af20284392562543ac5dc34743d8995d901ad4ef5742c6664ecc1892 unknown_commands=0
2026-12-03 15:23:34 UTC  DONE  all conditions hold
```
