# How the run worked: Q57_39_57_290

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_39_57_290

Page: cote 57, scan 290. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:12 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=19
2026-12-03 15:09:54 UTC  CROP  P01 P01_c01.jpg scan_box=889,47,1011,113 size=700x379
2026-12-03 15:09:54 UTC  CROP  P03 P03_c01.jpg scan_box=1162,100,1331,168 size=700x282
2026-12-03 15:09:54 UTC  CROP  P06 P06_c01.jpg scan_box=796,171,1130,244 size=700x153
2026-12-03 15:09:54 UTC  CROP  P09 P09_c01.jpg scan_box=418,463,708,576 size=700x273
2026-12-03 15:09:54 UTC  CROP  P09 P09_c02.jpg scan_box=1022,456,1205,565 size=700x417
2026-12-03 15:09:55 UTC  CROP  P10 P10_c01.jpg scan_box=282,628,405,713 size=700x484
2026-12-03 15:09:55 UTC  CROP  P13 P13_c01.jpg scan_box=1275,789,1425,856 size=700x313
2026-12-03 15:09:55 UTC  CROP  P18 P18_c01.jpg scan_box=270,1306,415,1421 size=700x555 on=page.jpg
2026-12-03 15:09:55 UTC  CROP  P19 P19_c01.jpg scan_box=726,1304,935,1393 size=700x298
2026-12-03 15:09:56 UTC  CROP  X01 X01_c01.jpg scan_box=1168,172,1371,254 size=700x283 on=G01
2026-12-03 15:11:38 UTC  READINGS  places=8 letters=16 seen_sha256=d5da98a974428722991c462f0c686a75df374b0489ebb230b8fb2e14fee36853
2026-12-03 15:13:42 UTC  APPLY  places=8 changed=3 page_sha256=2d92c6f145df4366ff12d1097f9ad64946b388f3cb35f2008d01638cfe9fbe74 answers_sha256=4e32d12a465d12e80b3277c4f019880fb55e18242f2573feceb46a82aa090630 unknown_commands=0
2026-12-03 15:13:42 UTC  DONE  all conditions hold
2026-12-03 15:24:47 UTC  DONE  all conditions hold
```
