# How the run worked: Q156x6_10_156-6_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_10_156-6_079

Page: cote 156-6, scan 79. Written by tools/done.py from out/progress.log, 2026-12-03 12:23:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P25 (none (G04 x0.85)).

## The log

```
2026-12-03 12:16:40 UTC  PLACES  places=18 pictures=7 his=6 placed_by_map=28
2026-12-03 12:17:48 UTC  CROP  P01 P01_c01.jpg scan_box=677,26,787,96 size=700x445
2026-12-03 12:17:48 UTC  CROP  P04 P04_c01.jpg scan_box=271,291,353,354 size=700x538
2026-12-03 12:17:48 UTC  CROP  P05 P05_c01.jpg scan_box=719,274,1017,363 size=700x209
2026-12-03 12:17:48 UTC  CROP  P05 P05_c02.jpg scan_box=1072,342,1285,408 size=700x217
2026-12-03 12:17:48 UTC  CROP  P07 P07_c01.jpg scan_box=1073,405,1290,473 size=700x219
2026-12-03 12:17:48 UTC  CROP  P08 P08_c01.jpg scan_box=1384,382,1657,466 size=700x215
2026-12-03 12:17:48 UTC  CROP  P09 P09_c01.jpg scan_box=338,473,413,587 size=461x700
2026-12-03 12:17:49 UTC  CROP  P10 P10_c01.jpg scan_box=444,482,552,570 size=700x570
2026-12-03 12:17:49 UTC  CROP  P11 P11_c01.jpg scan_box=426,561,1021,649 size=700x104
2026-12-03 12:17:49 UTC  CROP  P11 P11_c02.jpg scan_box=1050,536,1579,624 size=700x116
2026-12-03 12:17:49 UTC  CROP  P17 P17_c01.jpg scan_box=707,1250,827,1325 size=700x438
2026-12-03 12:17:49 UTC  CROP  P21 P21_c01.jpg scan_box=620,1456,863,1534 size=700x225
2026-12-03 12:17:49 UTC  CROP  P22 P22_c01.jpg scan_box=986,1457,1095,1508 size=700x328
2026-12-03 12:17:49 UTC  CROP  P24 P24_c01.jpg scan_box=949,1497,1116,1578 size=700x340
2026-12-03 12:17:50 UTC  CROP  P26 P26_c01.jpg scan_box=811,1682,958,1753 size=700x338 on=G05
2026-12-03 12:17:50 UTC  CROP  P27 P27_c01.jpg scan_box=575,1750,1196,1873 size=700x139
2026-12-03 12:17:50 UTC  CROP  P28 P28_c01.jpg scan_box=835,2047,1195,2188 size=700x274
2026-12-03 12:17:50 UTC  CROP  P29 P29_c01.jpg scan_box=11,1764,360,2347 size=419x700 on=G06
2026-12-03 12:18:34 UTC  CROP  P29 P29_c02.jpg scan_box=15,1679,563,2334 size=586x700 on=page.jpg
2026-12-03 12:18:34 UTC  CROP  P28 P28_c02.jpg scan_box=271,2257,743,2345 size=700x131 on=G06
2026-12-03 12:19:40 UTC  READINGS  places=18 letters=32 seen_sha256=b58f264bbb37b8f876f4be76061d1e5535e70ef60cb521984bced80bc83cbac9
2026-12-03 12:21:44 UTC  CROP  P15 P15_c01.jpg scan_box=726,1083,811,1137 size=700x445
2026-12-03 12:21:44 UTC  CROP  P28 P28_c03.jpg scan_box=454,2121,768,2201 size=700x178
2026-12-03 12:23:25 UTC  APPLY  places=18 changed=14 page_sha256=6360efe5126fc5fdddd26b2778c240dd0c70965b9084f300244a7f232d682a99 answers_sha256=54dbb0aaeb23c431529b28aee4a8f098f01efdaa6cea63faf663a843bde2d61b unknown_commands=0
2026-12-03 12:23:25 UTC  DONE  all conditions hold
```
