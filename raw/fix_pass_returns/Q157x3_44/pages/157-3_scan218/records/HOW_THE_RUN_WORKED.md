# How the run worked: Q157x3_44_157-3_218

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_44_157-3_218

Page: cote 157-3, scan 218. Written by tools/done.py from out/progress.log, 2026-12-03 18:29:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 5 |

| decided by | places |
|---|---|
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:26:05 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=10
2026-12-03 18:26:41 UTC  CROP  P01 P01_c01.jpg scan_box=545,286,1081,382 size=700x125
2026-12-03 18:26:41 UTC  CROP  P01 P01_c02.jpg scan_box=1104,258,1574,372 size=700x170
2026-12-03 18:26:41 UTC  CROP  P02 P02_c01.jpg scan_box=694,498,936,588 size=700x260
2026-12-03 18:26:41 UTC  CROP  P03 P03_c01.jpg scan_box=707,605,968,701 size=700x257
2026-12-03 18:26:41 UTC  CROP  P05 P05_c01.jpg scan_box=665,1072,944,1175 size=700x258
2026-12-03 18:26:41 UTC  CROP  P05 P05_c02.jpg scan_box=677,1257,994,1359 size=700x225
2026-12-03 18:26:42 UTC  CROP  P10 P10_c01.jpg scan_box=766,1941,906,2043 size=700x510
2026-12-03 18:26:42 UTC  CROP  P10 P10_c02.jpg scan_box=787,2188,925,2280 size=700x467
2026-12-03 18:27:33 UTC  READINGS  places=5 letters=5 seen_sha256=837772489715b594a483bc02ee3db990d3f66598630fc60ca565dc96e912a175
2026-12-03 18:28:26 UTC  CROP  P05 P05_c03.jpg scan_box=634,1200,729,1294 size=700x693
2026-12-03 18:28:26 UTC  CROP  P10 P10_c03.jpg scan_box=646,2140,1022,2298 size=700x294
2026-12-03 18:28:26 UTC  CROP  X01 X01_c01.jpg scan_box=1375,376,1462,437 size=700x491 on=G01
2026-12-03 18:29:21 UTC  APPLY  places=5 changed=6 page_sha256=129918386679845092d159448edd63832c89aa42e08e7486601014afd8f67183 answers_sha256=623bb3a4c6f63ef138e0666884a6b20fabde4698e34d4c98810f0563f5fbd1bc unknown_commands=0
2026-12-03 18:29:21 UTC  DONE  all conditions hold
```
