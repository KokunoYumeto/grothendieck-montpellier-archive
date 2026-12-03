# How the run worked: Q157x4_50_157-4_251

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_50_157-4_251

Page: cote 157-4, scan 251. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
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
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:14 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=14
2026-12-03 15:32:53 UTC  CROP  P01 P01_c01.jpg scan_box=557,97,769,180 size=700x274
2026-12-03 15:32:53 UTC  CROP  P03 P03_c01.jpg scan_box=714,228,879,282 size=700x229
2026-12-03 15:32:53 UTC  CROP  P04 P04_c01.jpg scan_box=1376,164,1653,280 size=700x293
2026-12-03 15:32:54 UTC  CROP  P06 P06_c01.jpg scan_box=1281,358,1462,510 size=700x588
2026-12-03 15:32:54 UTC  CROP  P07 P07_c01.jpg scan_box=1210,703,1603,794 size=700x162
2026-12-03 15:32:54 UTC  CROP  P08 P08_c01.jpg scan_box=359,1081,532,1232 size=700x611
2026-12-03 15:32:54 UTC  CROP  P09 P09_c01.jpg scan_box=458,1039,749,1136 size=700x233
2026-12-03 15:32:55 UTC  CROP  P10 P10_c01.jpg scan_box=741,1090,1654,1230 size=700x107
2026-12-03 15:32:55 UTC  CROP  P11 P11_c01.jpg scan_box=1205,1143,1502,1232 size=700x210
2026-12-03 15:32:55 UTC  CROP  P12 P12_c01.jpg scan_box=623,2233,974,2321 size=700x175
2026-12-03 15:32:56 UTC  CROP  P13 P13_c01.jpg scan_box=546,2294,1040,2344 size=700x71
2026-12-03 15:32:56 UTC  CROP  P14 P14_c01.jpg scan_box=1061,2287,1428,2344 size=700x109
2026-12-03 15:33:44 UTC  CROP  P13 P13_c02.jpg scan_box=635,2266,1030,2347 size=700x144 on=G03
2026-12-03 15:33:44 UTC  CROP  P14 P14_c02.jpg scan_box=1224,2252,1454,2347 size=700x289 on=G03
2026-12-03 15:34:16 UTC  READINGS  places=12 letters=12 seen_sha256=65782cdb16f2ffffbdbdc8869e1f93706d1cf142865ffebdb3bacc2bdc6bf519
2026-12-03 15:35:18 UTC  CROP  X01 X01_c01.jpg scan_box=576,764,769,853 size=700x323 on=G02
2026-12-03 15:35:55 UTC  APPLY  places=12 changed=10 page_sha256=2a41e5bd6b5cbe58fad8680c364bd1c8c0db21793afe8bbf64ae0ae5ac6634b5 answers_sha256=c70b83b01b88471ab807d9c36d7ed98c020b1b353e68e02891060905ebd6631f unknown_commands=0
2026-12-03 15:35:56 UTC  DONE  all conditions hold
2026-12-03 15:59:05 UTC  DONE  all conditions hold
```
