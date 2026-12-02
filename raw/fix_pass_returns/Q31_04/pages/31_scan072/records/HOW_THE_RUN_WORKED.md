# How the run worked: Q31_04_31_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_04_31_072

Page: cote 31, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 09:18:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:39:33 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=21
2026-12-02 08:47:53 UTC  CROP  P07 P07_c01.jpg scan_box=559,1350,739,1404 size=700x210 on=G04
2026-12-02 08:47:53 UTC  CROP  P08 P08_c01.jpg scan_box=305,1276,588,1363 size=700x215 on=G04
2026-12-02 08:47:54 UTC  CROP  P09 P09_c01.jpg scan_box=1099,1203,1340,1280 size=700x224 on=G03
2026-12-02 08:47:54 UTC  CROP  P10 P10_c01.jpg scan_box=606,1128,1208,1194 size=700x77 on=G03
2026-12-02 08:47:54 UTC  CROP  P11 P11_c01.jpg scan_box=970,989,1508,1061 size=700x94 on=G03
2026-12-02 08:47:54 UTC  CROP  P14 P14_c01.jpg scan_box=1224,588,1417,691 size=700x374 on=G02
2026-12-02 08:47:54 UTC  CROP  P15 P15_c01.jpg scan_box=1038,542,1208,592 size=700x206 on=G02
2026-12-02 08:47:54 UTC  CROP  P18 P18_c01.jpg scan_box=897,230,1076,286 size=700x219 on=G01
2026-12-02 08:47:55 UTC  CROP  P19 P19_c01.jpg scan_box=1013,88,1244,169 size=700x245 on=page.jpg
2026-12-02 08:47:55 UTC  CROP  P20 P20_c01.jpg scan_box=46,84,491,172 size=700x138 on=page.jpg
2026-12-02 08:48:32 UTC  READINGS  places=10 letters=19 seen_sha256=2f39563f537646c09d9c78759acfd424a9b508d226c123aa191f29e21c6f9236
2026-12-02 08:49:27 UTC  CROP  P11 P11_c02.jpg scan_box=344,992,713,1063 size=700x135 on=G03
2026-12-02 08:50:12 UTC  APPLY  places=10 changed=5 page_sha256=f5936d010d39d4f5dc84d252dc5427fed3cc4884ff8135ea4fc2687b9226e887 answers_sha256=29fa65ce3bba11e9ea6941379b68b5137a423cbc616e0928953598d1241301c9 unknown_commands=0
2026-12-02 08:50:12 UTC  DONE  all conditions hold
2026-12-02 09:18:19 UTC  DONE  all conditions hold
```
