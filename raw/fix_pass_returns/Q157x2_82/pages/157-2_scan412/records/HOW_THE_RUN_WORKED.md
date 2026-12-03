# How the run worked: Q157x2_82_157-2_412

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_82_157-2_412

Page: cote 157-2, scan 412. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:16:50 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=19
2026-12-03 16:18:51 UTC  CROP  P01 P01_c01.jpg scan_box=772,123,984,366 size=611x700
2026-12-03 16:18:51 UTC  CROP  P01 P01_c02.jpg scan_box=995,126,1301,366 size=700x549
2026-12-03 16:18:52 UTC  CROP  P05 P05_c01.jpg scan_box=1248,690,1361,750 size=700x372
2026-12-03 16:18:52 UTC  CROP  P08 P08_c01.jpg scan_box=1055,984,1168,1064 size=700x496
2026-12-03 16:18:52 UTC  CROP  P10 P10_c01.jpg scan_box=532,1409,579,1478 size=477x700
2026-12-03 16:18:52 UTC  CROP  P14 P14_c01.jpg scan_box=199,1852,586,2048 size=700x355 on=page.jpg
2026-12-03 16:18:52 UTC  CROP  P15 P15_c01.jpg scan_box=666,1887,1029,2001 size=700x220
2026-12-03 16:18:52 UTC  CROP  P16 P16_c01.jpg scan_box=1100,2037,1252,2131 size=700x433
2026-12-03 16:18:53 UTC  CROP  P17 P17_c01.jpg scan_box=469,2218,584,2302 size=700x511
2026-12-03 16:18:53 UTC  CROP  P18 P18_c01.jpg scan_box=1383,2160,1606,2237 size=700x242
2026-12-03 16:18:53 UTC  CROP  P19 P19_c01.jpg scan_box=972,2243,1153,2337 size=700x364
2026-12-03 16:21:01 UTC  READINGS  places=10 letters=10 seen_sha256=2123cefd48f6ac6fb88f07f6511752c31e5d75d0d3f66d45afe30cf8efe23044
2026-12-03 16:21:34 UTC  CROP  X01 X01_c01.jpg scan_box=1012,611,1310,694 size=700x195 on=G02
2026-12-03 16:21:35 UTC  CROP  X02 X02_c01.jpg scan_box=762,1171,1018,1246 size=700x205 on=G03
2026-12-03 16:24:04 UTC  APPLY  places=10 changed=8 page_sha256=9d2a1c141ab40375b93a9e7905db0b69e0b4c00e149c6b8b1821891a1fdff088 answers_sha256=62eb2ff853292b07fd49eabe1812a6b2e9d3cbfc2e9648196a35d837e14bf9fa unknown_commands=0
2026-12-03 16:24:04 UTC  DONE  all conditions hold
2026-12-03 16:24:51 UTC  DONE  all conditions hold
```
