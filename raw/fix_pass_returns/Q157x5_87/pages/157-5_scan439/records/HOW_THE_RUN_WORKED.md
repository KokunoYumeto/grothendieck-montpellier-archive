# How the run worked: Q157x5_87_157-5_439

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_87_157-5_439

Page: cote 157-5, scan 439. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:24 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=25
2026-12-03 15:44:55 UTC  CROP  P03 P03_c01.jpg scan_box=1070,142,1662,244 size=700x121
2026-12-03 15:44:56 UTC  CROP  P05 P05_c01.jpg scan_box=287,249,965,325 size=700x78
2026-12-03 15:44:56 UTC  CROP  P09 P09_c01.jpg scan_box=217,505,769,609 size=700x132
2026-12-03 15:44:56 UTC  CROP  P11 P11_c01.jpg scan_box=1292,468,1515,526 size=700x182
2026-12-03 15:44:56 UTC  CROP  P14 P14_c01.jpg scan_box=998,1193,1261,1263 size=700x186
2026-12-03 15:44:57 UTC  CROP  P15 P15_c01.jpg scan_box=470,1331,588,1424 size=700x552
2026-12-03 15:44:57 UTC  CROP  P19 P19_c01.jpg scan_box=158,1921,238,2014 size=602x700
2026-12-03 15:44:57 UTC  CROP  P23 P23_c01.jpg scan_box=445,2092,772,2182 size=700x193
2026-12-03 15:44:58 UTC  CROP  P24 P24_c01.jpg scan_box=234,2159,345,2219 size=700x378
2026-12-03 15:44:58 UTC  CROP  P26 P26_c01.jpg scan_box=15,59,315,339 size=700x653 on=page.jpg
2026-12-03 15:44:58 UTC  CROP  P26 P26_c02.jpg scan_box=15,331,327,562 size=700x518 on=page.jpg
2026-12-03 15:46:21 UTC  CROP  X01 X01_c01.jpg scan_box=1075,605,1300,698 size=700x289 on=G02
2026-12-03 15:47:11 UTC  READINGS  places=10 letters=10 seen_sha256=e4df258373dfdb615803194d4e8a8f07007b7cb782b06d5c426c1a64de02b620
2026-12-03 15:48:29 UTC  CROP  X02 X02_c01.jpg scan_box=1414,967,1520,1033 size=700x436 on=G02
2026-12-03 15:52:13 UTC  APPLY  places=10 changed=8 page_sha256=583672dc104658aa9947e680d51679167cb08a392db207f45f62cd9259045237 answers_sha256=7bb5cfa409f793d2085dbaf27c18577ca61d04aea4ee7435d2a54f1e011c0dc9 unknown_commands=0
2026-12-03 15:52:13 UTC  DONE  all conditions hold
2026-12-03 16:02:26 UTC  DONE  all conditions hold
```
