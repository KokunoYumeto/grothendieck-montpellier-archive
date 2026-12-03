# How the run worked: Q157x1_42_157-1_211

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_42_157-1_211

Page: cote 157-1, scan 211. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:23 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=16
2026-12-03 15:41:12 UTC  CROP  P01 P01_c01.jpg scan_box=466,84,588,170 size=700x493
2026-12-03 15:41:12 UTC  CROP  P02 P02_c01.jpg scan_box=223,554,406,645 size=700x348
2026-12-03 15:41:13 UTC  CROP  P03 P03_c01.jpg scan_box=1103,591,1256,669 size=700x357
2026-12-03 15:41:13 UTC  CROP  P04 P04_c01.jpg scan_box=652,671,1518,786 size=700x93
2026-12-03 15:41:13 UTC  CROP  P06 P06_c01.jpg scan_box=920,1612,1156,1690 size=700x231
2026-12-03 15:41:13 UTC  CROP  P07 P07_c01.jpg scan_box=931,1659,1527,1805 size=700x171
2026-12-03 15:41:14 UTC  CROP  P08 P08_c01.jpg scan_box=679,1795,858,1944 size=700x583
2026-12-03 15:41:14 UTC  CROP  P08 P08_c02.jpg scan_box=851,1795,1068,1907 size=700x361
2026-12-03 15:41:14 UTC  CROP  P09 P09_c01.jpg scan_box=1015,1895,1075,1987 size=457x700
2026-12-03 15:41:15 UTC  CROP  P10 P10_c01.jpg scan_box=1051,1875,1313,2001 size=700x337
2026-12-03 15:41:15 UTC  CROP  P11 P11_c01.jpg scan_box=678,1985,864,2127 size=700x534
2026-12-03 15:41:15 UTC  CROP  P11 P11_c02.jpg scan_box=868,1998,1110,2096 size=700x283
2026-12-03 15:41:15 UTC  CROP  P12 P12_c01.jpg scan_box=634,2111,938,2223 size=700x258
2026-12-03 15:41:16 UTC  CROP  P13 P13_c01.jpg scan_box=295,2229,382,2311 size=700x660
2026-12-03 15:41:16 UTC  CROP  P14 P14_c01.jpg scan_box=1417,2186,1616,2254 size=700x239
2026-12-03 15:41:16 UTC  CROP  P15 P15_c01.jpg scan_box=344,2270,600,2348 size=700x213
2026-12-03 15:41:16 UTC  CROP  P16 P16_c01.jpg scan_box=1364,2216,1625,2289 size=700x196
2026-12-03 15:41:17 UTC  CROP  P17 P17_c01.jpg scan_box=279,1093,715,1613 size=587x700 on=page.jpg
2026-12-03 15:41:17 UTC  CROP  P17 P17_c02.jpg scan_box=19,1337,403,2000 size=405x700 on=page.jpg
2026-12-03 15:43:38 UTC  READINGS  places=16 letters=16 seen_sha256=f458a15364d705dfa7df4474d40ac520b0618d7c1d76ded364f2faafbbdcfe39
2026-12-03 15:45:58 UTC  CROP  X01 X01_c01.jpg scan_box=1068,2229,1169,2294 size=700x450 on=G05
2026-12-03 15:47:59 UTC  APPLY  places=16 changed=14 page_sha256=e5fcc279b9f82edd9d92257b60348473ec072ac915aed44223363056c8065a2f answers_sha256=35858430cb338fbfae1b09ac534eef94d58d3e003053e970530b919cbc843b93 unknown_commands=0
2026-12-03 15:47:59 UTC  DONE  all conditions hold
```
