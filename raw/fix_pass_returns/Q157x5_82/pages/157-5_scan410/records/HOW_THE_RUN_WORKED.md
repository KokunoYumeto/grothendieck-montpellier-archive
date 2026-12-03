# How the run worked: Q157x5_82_157-5_410

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_82_157-5_410

Page: cote 157-5, scan 410. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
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
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:18 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=21
2026-12-03 15:23:24 UTC  CROP  P02 P02_c01.jpg scan_box=333,108,444,208 size=700x631
2026-12-03 15:23:25 UTC  CROP  P04 P04_c01.jpg scan_box=1148,123,1278,199 size=700x409
2026-12-03 15:23:25 UTC  CROP  P04 P04_c02.jpg scan_box=1512,110,1677,207 size=700x412
2026-12-03 15:23:26 UTC  CROP  P06 P06_c01.jpg scan_box=1184,200,1369,312 size=700x424
2026-12-03 15:23:27 UTC  CROP  P08 P08_c01.jpg scan_box=745,560,866,649 size=700x515
2026-12-03 15:23:28 UTC  CROP  P11 P11_c01.jpg scan_box=637,758,1473,881 size=700x103
2026-12-03 15:23:28 UTC  CROP  P12 P12_c01.jpg scan_box=769,1137,1233,1271 size=700x202
2026-12-03 15:23:29 UTC  CROP  P12 P12_c02.jpg scan_box=330,1083,530,1215 size=700x462
2026-12-03 15:23:30 UTC  CROP  P13 P13_c01.jpg scan_box=265,1328,609,1456 size=700x260
2026-12-03 15:23:31 UTC  CROP  P18 P18_c01.jpg scan_box=617,1785,749,1873 size=700x467
2026-12-03 15:23:31 UTC  CROP  P20 P20_c01.jpg scan_box=676,2035,914,2231 size=700x576
2026-12-03 15:23:32 UTC  CROP  P21 P21_c01.jpg scan_box=853,2238,1530,2317 size=700x82
2026-12-03 15:24:26 UTC  CROP  P06 P06_c02.jpg scan_box=1578,213,1671,312 size=658x700
2026-12-03 15:24:27 UTC  CROP  P11 P11_c02.jpg scan_box=1206,745,1473,847 size=700x267
2026-12-03 15:25:17 UTC  READINGS  places=10 letters=10 seen_sha256=f36a7723cf4454399fdb9b175273d3f22fd2350429b4de383982dbf89f69e843
2026-12-03 15:26:33 UTC  CROP  P04 P04_c03.jpg scan_box=1282,122,1432,211 size=700x415
2026-12-03 15:26:33 UTC  CROP  P20 P20_c02.jpg scan_box=314,2135,422,2231 size=700x622
2026-12-03 15:28:49 UTC  APPLY  places=10 changed=8 page_sha256=2b7bb71bebd52dba48d13ac611f86e3cc0e348daedc8d538250b397328b91a3e answers_sha256=dbe7935e2a8a87c8cd7215dd0d77dd343b166b7d9d1ad88f78a8165b45170192 unknown_commands=0
2026-12-03 15:28:50 UTC  DONE  all conditions hold
```
