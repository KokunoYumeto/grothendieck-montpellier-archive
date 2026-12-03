# How the run worked: Q157x5_23_157-5_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_23_157-5_116

Page: cote 157-5, scan 116. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:03 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=22
2026-12-03 15:49:40 UTC  CROP  P01 P01_c01.jpg scan_box=259,72,533,151 size=700x202
2026-12-03 15:49:40 UTC  CROP  P02 P02_c01.jpg scan_box=722,57,1078,146 size=700x175
2026-12-03 15:49:41 UTC  CROP  P03 P03_c01.jpg scan_box=147,123,871,204 size=700x78 on=page.jpg
2026-12-03 15:49:41 UTC  CROP  P04 P04_c01.jpg scan_box=588,173,1022,259 size=700x139
2026-12-03 15:49:41 UTC  CROP  P05 P05_c01.jpg scan_box=1293,249,1430,327 size=700x399
2026-12-03 15:49:41 UTC  CROP  P06 P06_c01.jpg scan_box=581,389,931,483 size=700x188
2026-12-03 15:49:41 UTC  CROP  P07 P07_c01.jpg scan_box=979,307,1563,401 size=700x113
2026-12-03 15:49:42 UTC  CROP  P09 P09_c01.jpg scan_box=1327,411,1503,491 size=700x318
2026-12-03 15:49:42 UTC  CROP  P11 P11_c01.jpg scan_box=272,565,850,675 size=700x133
2026-12-03 15:49:42 UTC  CROP  P15 P15_c01.jpg scan_box=308,1217,508,1332 size=700x402
2026-12-03 15:49:42 UTC  CROP  P15 P15_c02.jpg scan_box=1056,1122,1224,1218 size=700x400
2026-12-03 15:49:43 UTC  CROP  P15 P15_c03.jpg scan_box=776,1136,926,1248 size=700x523
2026-12-03 15:49:43 UTC  CROP  P17 P17_c01.jpg scan_box=1326,1440,1542,1594 size=700x499
2026-12-03 15:49:43 UTC  CROP  P21 P21_c01.jpg scan_box=349,2061,911,2192 size=700x163
2026-12-03 15:52:28 UTC  CROP  P07 P07_c02.jpg scan_box=1173,315,1269,363 size=700x350
2026-12-03 15:53:15 UTC  READINGS  places=12 letters=12 seen_sha256=d495a5af0558a30cdc4b1be023dd82d734242325bf6d821e30ec7c09daf4be62
2026-12-03 15:57:48 UTC  CROP  X01 X01_c01.jpg scan_box=721,2005,815,2055 size=700x372 on=G04
2026-12-03 15:59:39 UTC  APPLY  places=12 changed=11 page_sha256=793d67e1d392b4b32437955055009afa6405016e35bb05d2a65e6544c3f1e913 answers_sha256=f515acb51bb26ae79d726cf1439955afb5e2b806fa49b36086b6165c5b7b856a unknown_commands=0
2026-12-03 15:59:39 UTC  DONE  all conditions hold
```
