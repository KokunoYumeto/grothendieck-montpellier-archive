# How the run worked: Q157x3_16_157-3_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_16_157-3_081

Page: cote 157-3, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 18:46:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:36:49 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=15
2026-12-03 18:38:46 UTC  CROP  P06 P06_c01.jpg scan_box=758,876,867,966 size=700x578
2026-12-03 18:38:46 UTC  CROP  P07 P07_c01.jpg scan_box=258,1185,407,1285 size=700x470
2026-12-03 18:38:46 UTC  CROP  P08 P08_c01.jpg scan_box=535,1158,720,1257 size=700x375
2026-12-03 18:38:46 UTC  CROP  P11 P11_c01.jpg scan_box=396,1267,746,1407 size=700x280
2026-12-03 18:38:47 UTC  CROP  P12 P12_c01.jpg scan_box=920,1287,1430,1469 size=700x250
2026-12-03 18:38:47 UTC  CROP  P13 P13_c01.jpg scan_box=1124,1961,1256,2084 size=700x652
2026-12-03 18:38:47 UTC  CROP  P14 P14_c01.jpg scan_box=408,2133,667,2246 size=700x305
2026-12-03 18:38:47 UTC  CROP  P16 P16_c01.jpg scan_box=180,1021,498,1435 size=538x700
2026-12-03 18:38:47 UTC  CROP  X01 X01_c01.jpg scan_box=1312,2014,1462,2143 size=700x602 on=G02
2026-12-03 18:38:47 UTC  CROP  X02 X02_c01.jpg scan_box=260,942,513,1059 size=700x324 on=M01
2026-12-03 18:40:52 UTC  READINGS  places=8 letters=8 seen_sha256=9c7524993958d54abd250512efa391648ced8cf5857b28c92c992a530e87cc7d
2026-12-03 18:43:45 UTC  CROP  X03 X03_c01.jpg scan_box=1013,234,1322,333 size=700x224 on=G01
2026-12-03 18:45:49 UTC  APPLY  places=8 changed=9 page_sha256=9f154072b93fdac9c541a6cda55dafaac768123c45d2e23c49dbfa77e4929641 answers_sha256=b42bc44c1b427c66c3d19988e84fe706f0b7183db7ee62411dc1d0a423e179ea unknown_commands=0
2026-12-03 18:45:49 UTC  DONE  all conditions hold
2026-12-03 18:46:26 UTC  DONE  all conditions hold
```
