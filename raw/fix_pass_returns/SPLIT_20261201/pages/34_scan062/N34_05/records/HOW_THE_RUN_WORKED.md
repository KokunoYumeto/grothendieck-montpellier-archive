# How the run worked: N34_05_34_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_05_34_062

Page: cote 34, scan 62. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:40:49 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=3
2026-12-01 17:41:39 UTC  CROP  P08 P08_c01.jpg scan_box=1054,396,1635,501 size=700x127
2026-12-01 17:41:41 UTC  CROP  P09 P09_c01.jpg scan_box=506,552,754,650 size=700x277
2026-12-01 17:41:42 UTC  CROP  P12 P12_c01.jpg scan_box=635,852,744,934 size=700x527
2026-12-01 17:41:42 UTC  CROP  P23 P23_c01.jpg scan_box=742,925,1198,1014 size=700x137 on=G02
2026-12-01 17:41:44 UTC  CROP  P23 P23_c02.jpg scan_box=1109,912,1594,1015 size=700x149 on=G02
2026-12-01 17:42:21 UTC  READINGS  places=4 letters=8 seen_sha256=294a62bf20b8c40b1f276513e1ff9a7b491ebb0c2e463e546cb73e922a52fa59
2026-12-01 17:43:03 UTC  CROP  P23 P23_c03.jpg scan_box=635,927,758,1018 size=700x518 on=G02
2026-12-01 17:43:34 UTC  APPLY  places=4 changed=2 page_sha256=4ed6e992b52ae2c8b2114f769689e6e9e88d9880e960cd7788666b6feec79568 answers_sha256=f35de12b678847c055e083c433744e99e050475ec4b357c2fe9e16c696b5ec90 unknown_commands=0
2026-12-01 17:43:34 UTC  DONE  all conditions hold
2026-12-01 18:11:06 UTC  DONE  all conditions hold
```
