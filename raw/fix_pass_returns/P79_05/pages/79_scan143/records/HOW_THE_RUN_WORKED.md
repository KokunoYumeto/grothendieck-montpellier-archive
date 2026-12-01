# How the run worked: P79_05_79_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_05_79_143

Page: cote 79, scan 143. Written by tools/done.py from out/progress.log, 2026-12-01 18:38:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:33:40 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=22
2026-12-01 18:34:38 UTC  CROP  P01 P01_c01.jpg scan_box=1116,133,1404,217 size=700x204
2026-12-01 18:34:38 UTC  CROP  P02 P02_c01.jpg scan_box=1203,241,1591,325 size=700x152
2026-12-01 18:34:38 UTC  CROP  P03 P03_c01.jpg scan_box=617,560,1279,642 size=700x87
2026-12-01 18:34:39 UTC  CROP  P03 P03_c02.jpg scan_box=1376,530,1680,662 size=700x304 on=page.jpg
2026-12-01 18:34:39 UTC  CROP  P04 P04_c01.jpg scan_box=881,703,1061,813 size=700x428
2026-12-01 18:34:40 UTC  CROP  P04 P04_c02.jpg scan_box=1055,703,1434,809 size=700x196
2026-12-01 18:34:41 UTC  CROP  P06 P06_c01.jpg scan_box=1238,859,1473,945 size=700x256
2026-12-01 18:34:42 UTC  CROP  P07 P07_c01.jpg scan_box=924,1006,1049,1099 size=700x521
2026-12-01 18:34:42 UTC  CROP  P08 P08_c01.jpg scan_box=1277,1007,1440,1122 size=700x494
2026-12-01 18:34:43 UTC  CROP  P10 P10_c01.jpg scan_box=676,1127,965,1214 size=700x211
2026-12-01 18:34:44 UTC  CROP  P11 P11_c01.jpg scan_box=984,1124,1289,1194 size=700x161
2026-12-01 18:34:45 UTC  CROP  P14 P14_c01.jpg scan_box=652,1291,876,1397 size=700x331
2026-12-01 18:34:45 UTC  CROP  P17 P17_c01.jpg scan_box=226,1605,834,1752 size=700x169
2026-12-01 18:34:45 UTC  CROP  P17 P17_c02.jpg scan_box=982,1547,1610,1717 size=700x189
2026-12-01 18:34:46 UTC  CROP  P17 P17_c03.jpg scan_box=558,1731,960,1862 size=700x228
2026-12-01 18:34:46 UTC  CROP  P17 P17_c04.jpg scan_box=780,1952,1121,2042 size=700x185
2026-12-01 18:34:46 UTC  CROP  P19 P19_c01.jpg scan_box=1087,2027,1610,2143 size=700x155
2026-12-01 18:34:47 UTC  CROP  P22 P22_c01.jpg scan_box=1051,2156,1597,2289 size=700x171
2026-12-01 18:35:47 UTC  READINGS  places=17 letters=34 seen_sha256=a22d8c84fbcd5e2023bd9301c80004594d054b4fdfdca4814642247a3a480879
2026-12-01 18:36:14 UTC  CROP  P17 P17_c05.jpg scan_box=623,1874,1303,1964 size=700x93
2026-12-01 18:36:15 UTC  CROP  P03 P03_c03.jpg scan_box=1450,467,1587,526 size=700x301
2026-12-01 18:38:42 UTC  APPLY  places=17 changed=6 page_sha256=476207c2e767dd136351049eefe43d4ca7e1a2571576818aadfac989a3ec8c4d answers_sha256=bdeb558cd0cdbb218349e6199288c891d0172e5044c0e15ad3a6286ae35e53b2 unknown_commands=0
2026-12-01 18:38:43 UTC  DONE  all conditions hold
```
