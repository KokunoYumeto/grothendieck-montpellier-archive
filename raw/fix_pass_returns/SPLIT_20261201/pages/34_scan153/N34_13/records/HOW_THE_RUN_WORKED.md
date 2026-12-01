# How the run worked: N34_13_34_153

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_13_34_153

Page: cote 34, scan 153. Written by tools/done.py from out/progress.log, 2026-12-01 18:04:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:51:05 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=6
2026-12-01 17:51:21 UTC  CROP  P01 P01_c01.jpg scan_box=882,58,1227,146 size=700x179
2026-12-01 17:51:22 UTC  CROP  P02 P02_c01.jpg scan_box=360,124,455,207 size=700x612
2026-12-01 17:51:23 UTC  CROP  P03 P03_c01.jpg scan_box=597,172,835,274 size=700x300
2026-12-01 17:51:23 UTC  CROP  P03 P03_c02.jpg scan_box=902,164,1215,270 size=700x237
2026-12-01 17:51:24 UTC  CROP  P06 P06_c01.jpg scan_box=259,569,341,677 size=531x700
2026-12-01 17:51:24 UTC  CROP  P08 P08_c01.jpg scan_box=578,775,782,846 size=700x244
2026-12-01 17:51:25 UTC  CROP  P14 P14_c01.jpg scan_box=919,2056,1031,2130 size=700x462
2026-12-01 17:51:43 UTC  CROP  P06 P06_c02.jpg scan_box=811,650,895,721 size=700x592 on=G03
2026-12-01 17:51:43 UTC  CROP  P15 P15_c01.jpg scan_box=343,1434,957,1591 size=700x179 on=page.jpg
2026-12-01 17:52:02 UTC  READINGS  places=7 letters=13 seen_sha256=8ff7d3370420d1ffacbfc3ca984bddc39d1bf54d5b7507caac1dbf34a2376c29
2026-12-01 17:52:26 UTC  APPLY  places=7 changed=3 page_sha256=fc4410650d96716cb07b4d4baac365acd3460d1ffee565fef08f5330c19afd34 answers_sha256=9ed80e94d9c48a2c1ed25cda92df5962656d92c99cbfcea97a9823c9a2a4ece1 unknown_commands=0
2026-12-01 17:52:26 UTC  DONE  all conditions hold
2026-12-01 18:04:00 UTC  DONE  all conditions hold
```
