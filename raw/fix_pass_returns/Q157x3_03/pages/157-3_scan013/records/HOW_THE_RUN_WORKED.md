# How the run worked: Q157x3_03_157-3_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_03_157-3_013

Page: cote 157-3, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 18:19:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:15:53 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=12
2026-12-03 18:16:39 UTC  CROP  P03 P03_c01.jpg scan_box=262,455,507,546 size=700x260
2026-12-03 18:16:39 UTC  CROP  P06 P06_c01.jpg scan_box=1244,697,1671,881 size=700x302 on=page.jpg
2026-12-03 18:16:39 UTC  CROP  P07 P07_c01.jpg scan_box=556,1017,686,1096 size=700x425
2026-12-03 18:16:39 UTC  CROP  P08 P08_c01.jpg scan_box=555,1224,683,1341 size=700x640
2026-12-03 18:16:39 UTC  CROP  P08 P08_c02.jpg scan_box=911,1204,1082,1323 size=700x487
2026-12-03 18:16:39 UTC  CROP  P08 P08_c03.jpg scan_box=1204,1186,1445,1318 size=700x383
2026-12-03 18:16:40 UTC  CROP  P09 P09_c01.jpg scan_box=867,1320,1094,1414 size=700x290
2026-12-03 18:16:40 UTC  CROP  P10 P10_c01.jpg scan_box=1259,1310,1491,1401 size=700x275
2026-12-03 18:16:40 UTC  CROP  P11 P11_c01.jpg scan_box=1103,1527,1372,1637 size=700x286
2026-12-03 18:16:40 UTC  CROP  P12 P12_c01.jpg scan_box=568,1719,700,1838 size=700x631
2026-12-03 18:16:40 UTC  CROP  P12 P12_c02.jpg scan_box=813,1836,932,1895 size=700x347
2026-12-03 18:17:43 UTC  READINGS  places=8 letters=8 seen_sha256=97206ac48753137bfe84a96259fabe9a2dfca964c2e8489ef5bae291b37b3c50
2026-12-03 18:18:27 UTC  CROP  X01 X01_c01.jpg scan_box=317,671,404,758 size=700x700 on=G01
2026-12-03 18:19:06 UTC  APPLY  places=8 changed=9 page_sha256=8c4f32fb882bb7af3816886a9453cc96661abb45b2dfad3d793eaefd53a32276 answers_sha256=a58f4700457c7eed24794a90d2314a4b8c8034882da17f5e27566707e862453e unknown_commands=0
2026-12-03 18:19:06 UTC  DONE  all conditions hold
```
