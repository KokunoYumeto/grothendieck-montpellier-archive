# How the run worked: Q57_14_57_202

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_14_57_202

Page: cote 57, scan 202. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:35:35 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=26
2026-12-03 14:37:12 UTC  CROP  P02 P02_c01.jpg scan_box=646,298,798,379 size=700x373
2026-12-03 14:37:12 UTC  CROP  P04 P04_c01.jpg scan_box=305,396,549,476 size=700x230
2026-12-03 14:37:12 UTC  CROP  P06 P06_c01.jpg scan_box=1073,393,1359,463 size=700x171
2026-12-03 14:37:12 UTC  CROP  P08 P08_c01.jpg scan_box=1167,563,1491,669 size=700x229
2026-12-03 14:37:13 UTC  CROP  P10 P10_c01.jpg scan_box=710,746,857,838 size=700x438
2026-12-03 14:37:13 UTC  CROP  P14 P14_c01.jpg scan_box=361,1064,659,1130 size=700x155 on=G03
2026-12-03 14:37:14 UTC  CROP  P15 P15_c01.jpg scan_box=1147,1124,1361,1199 size=700x245
2026-12-03 14:37:14 UTC  CROP  P16 P16_c01.jpg scan_box=675,1205,845,1259 size=700x222
2026-12-03 14:37:14 UTC  CROP  P17 P17_c01.jpg scan_box=1010,1192,1423,1269 size=700x131
2026-12-03 14:37:14 UTC  CROP  P18 P18_c01.jpg scan_box=965,1236,1279,1314 size=700x174
2026-12-03 14:37:15 UTC  CROP  P19 P19_c01.jpg scan_box=1031,1468,1571,1577 size=700x141
2026-12-03 14:37:15 UTC  CROP  P21 P21_c01.jpg scan_box=1004,1577,1300,1644 size=700x158
2026-12-03 14:37:15 UTC  CROP  P22 P22_c01.jpg scan_box=533,1643,684,1702 size=700x274
2026-12-03 14:37:15 UTC  CROP  P24 P24_c01.jpg scan_box=691,1786,786,1861 size=700x553
2026-12-03 14:37:15 UTC  CROP  P26 P26_c01.jpg scan_box=426,1985,915,2053 size=700x97
2026-12-03 14:38:39 UTC  READINGS  places=15 letters=29 seen_sha256=c13439a717c5b545f364d96e175252ba5c4f67086fa6cc6724257f09205de8cc
2026-12-03 14:40:22 UTC  CROP  P02 P02_c02.jpg scan_box=1015,300,1089,365 size=700x615
2026-12-03 14:40:22 UTC  CROP  P08 P08_c02.jpg scan_box=1302,566,1408,668 size=700x674
2026-12-03 14:41:38 UTC  APPLY  places=15 changed=4 page_sha256=47ec165440d38da07db1098691adc99c43105db028ced0bf9690b420a8a6de26 answers_sha256=6c7a6a917da509cdd52879242660e7d40f060006153df29efd16423ceb9328f8 unknown_commands=0
2026-12-03 14:41:38 UTC  DONE  all conditions hold
2026-12-03 14:44:37 UTC  DONE  all conditions hold
2026-12-03 14:50:05 UTC  DONE  all conditions hold
```
