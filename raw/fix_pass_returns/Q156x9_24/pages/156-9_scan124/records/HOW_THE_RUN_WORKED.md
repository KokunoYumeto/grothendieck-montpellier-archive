# How the run worked: Q156x9_24_156-9_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_24_156-9_124

Page: cote 156-9, scan 124. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:35 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=8
2026-12-03 15:17:48 UTC  CROP  P01 P01_c01.jpg scan_box=1335,183,1614,307 size=700x311 on=page.jpg
2026-12-03 15:17:48 UTC  CROP  P02 P02_c01.jpg scan_box=1299,266,1527,394 size=700x393 on=page.jpg
2026-12-03 15:17:48 UTC  CROP  P03 P03_c01.jpg scan_box=1470,266,1662,391 size=700x456 on=page.jpg
2026-12-03 15:17:49 UTC  CROP  P04 P04_c01.jpg scan_box=661,354,917,466 size=700x306 on=page.jpg
2026-12-03 15:17:49 UTC  CROP  P05 P05_c01.jpg scan_box=896,358,1060,478 size=700x512 on=page.jpg
2026-12-03 15:17:49 UTC  CROP  P06 P06_c01.jpg scan_box=1206,468,1509,577 size=700x252
2026-12-03 15:17:49 UTC  CROP  P07 P07_c01.jpg scan_box=921,1029,1314,1150 size=700x216
2026-12-03 15:17:50 UTC  CROP  P09 P09_c01.jpg scan_box=225,1723,617,1849 size=700x225
2026-12-03 15:17:50 UTC  CROP  P10 P10_c01.jpg scan_box=1177,1757,1414,1846 size=700x263
2026-12-03 15:17:50 UTC  CROP  P11 P11_c01.jpg scan_box=1434,1751,1605,1834 size=700x340
2026-12-03 15:17:50 UTC  CROP  P12 P12_c01.jpg scan_box=857,1881,1213,1976 size=700x187
2026-12-03 15:17:51 UTC  CROP  P13 P13_c01.jpg scan_box=286,2137,745,2258 size=700x185
2026-12-03 15:17:51 UTC  CROP  P14 P14_c01.jpg scan_box=1410,2192,1597,2308 size=700x434
2026-12-03 15:19:20 UTC  READINGS  places=13 letters=26 seen_sha256=f25aec07f916496bff5f5c40bd5e867870c13468539fdb08e9cfedb15f2f2f49
2026-12-03 15:21:01 UTC  CROP  P05 P05_c02.jpg scan_box=777,15,881,96 size=700x545 on=page.jpg
2026-12-03 15:21:01 UTC  CROP  P13 P13_c02.jpg scan_box=372,2164,577,2251 size=700x297
2026-12-03 15:21:02 UTC  CROP  P09 P09_c02.jpg scan_box=470,1736,599,1811 size=700x407
2026-12-03 15:24:43 UTC  APPLY  places=13 changed=8 page_sha256=a03f07a8ec50af0f1e1a7b3168d304876f8366f454011358149765a5f5b4266f answers_sha256=ffc2f89b4e92edb77e4d280edb3af1019f21c75a3a1e7f8d733a737c39f47153 unknown_commands=0
2026-12-03 15:24:43 UTC  DONE  all conditions hold
2026-12-03 15:37:40 UTC  DONE  all conditions hold
```
