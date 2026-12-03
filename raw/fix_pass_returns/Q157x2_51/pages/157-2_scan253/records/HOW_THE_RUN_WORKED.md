# How the run worked: Q157x2_51_157-2_253

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_51_157-2_253

Page: cote 157-2, scan 253. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:37 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=28
2026-12-03 15:20:53 UTC  CROP  P02 P02_c01.jpg scan_box=648,170,776,248 size=700x427
2026-12-03 15:20:54 UTC  CROP  P03 P03_c01.jpg scan_box=957,238,1124,328 size=700x377
2026-12-03 15:20:54 UTC  CROP  P08 P08_c01.jpg scan_box=491,510,728,603 size=700x275
2026-12-03 15:20:54 UTC  CROP  P14 P14_c01.jpg scan_box=717,860,1232,992 size=700x179
2026-12-03 15:20:55 UTC  CROP  P15 P15_c01.jpg scan_box=245,1143,408,1236 size=700x399
2026-12-03 15:20:55 UTC  CROP  P16 P16_c01.jpg scan_box=496,1225,577,1311 size=659x700
2026-12-03 15:20:56 UTC  CROP  P18 P18_c01.jpg scan_box=336,1343,491,1437 size=700x425
2026-12-03 15:20:56 UTC  CROP  P19 P19_c01.jpg scan_box=867,1402,1176,1485 size=700x188 on=G03
2026-12-03 15:20:56 UTC  CROP  P22 P22_c01.jpg scan_box=280,1600,582,1717 size=700x271
2026-12-03 15:20:56 UTC  CROP  P23 P23_c01.jpg scan_box=686,1589,1055,1675 size=700x163
2026-12-03 15:20:57 UTC  CROP  P24 P24_c01.jpg scan_box=628,1760,1075,1884 size=700x194
2026-12-03 15:20:57 UTC  CROP  P26 P26_c01.jpg scan_box=294,2132,719,2207 size=700x124
2026-12-03 15:20:57 UTC  CROP  P29 P29_c01.jpg scan_box=561,1060,1044,1251 size=700x277 on=G02
2026-12-03 15:20:58 UTC  CROP  P29 P29_c02.jpg scan_box=1029,1011,1664,1334 size=700x356 on=G02
2026-12-03 15:20:59 UTC  CROP  P30 P30_c01.jpg scan_box=16,1939,283,2286 size=539x700
2026-12-03 15:20:59 UTC  CROP  P30 P30_c02.jpg scan_box=178,1708,492,1975 size=700x595
2026-12-03 15:22:27 UTC  READINGS  places=14 letters=14 seen_sha256=899cfedff08acbe1b9f84c1e3992ff2020aa76b15c8d58ca213f0495eaf10277
2026-12-03 15:23:27 UTC  CROP  P29 P29_c03.jpg scan_box=1367,1073,1580,1157 size=700x276 on=G02
2026-12-03 15:23:28 UTC  CROP  P30 P30_c03.jpg scan_box=267,1603,546,1779 size=700x442 on=page.jpg
2026-12-03 15:26:08 UTC  APPLY  places=14 changed=12 page_sha256=2b40ee93eceb30d54cfbc94781ff6554bf834303c4030fd0d3459e8e33bff586 answers_sha256=fd4bda9e75e7a76d405eafdcb0a024431d5b452e6cf9251e8095a780cd5354fd unknown_commands=0
2026-12-03 15:26:08 UTC  DONE  all conditions hold
```
