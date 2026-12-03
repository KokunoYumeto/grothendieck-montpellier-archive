# How the run worked: Q157x2_19_157-2_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_19_157-2_094

Page: cote 157-2, scan 94. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:59 UTC.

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
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:30 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=21
2026-12-03 15:58:39 UTC  CROP  P01 P01_c01.jpg scan_box=672,259,978,363 size=700x238
2026-12-03 15:58:39 UTC  CROP  P01 P01_c02.jpg scan_box=985,300,1239,380 size=700x220
2026-12-03 15:58:40 UTC  CROP  P03 P03_c01.jpg scan_box=1271,375,1348,470 size=567x700
2026-12-03 15:58:40 UTC  CROP  P04 P04_c01.jpg scan_box=634,568,780,657 size=700x427
2026-12-03 15:58:40 UTC  CROP  P05 P05_c01.jpg scan_box=274,751,457,829 size=700x298
2026-12-03 15:58:40 UTC  CROP  P08 P08_c01.jpg scan_box=587,894,899,986 size=700x206
2026-12-03 15:58:41 UTC  CROP  P12 P12_c01.jpg scan_box=968,1416,1054,1504 size=684x700
2026-12-03 15:58:41 UTC  CROP  P12 P12_c02.jpg scan_box=809,1552,919,1653 size=700x643
2026-12-03 15:58:41 UTC  CROP  P14 P14_c01.jpg scan_box=1059,1769,1263,1916 size=700x504
2026-12-03 15:58:41 UTC  CROP  P19 P19_c01.jpg scan_box=989,2163,1318,2249 size=700x183
2026-12-03 15:58:42 UTC  CROP  X01 X01_c01.jpg scan_box=1320,2077,1491,2155 size=700x319 on=G05
2026-12-03 15:59:34 UTC  READINGS  places=8 letters=8 seen_sha256=13fb473a523c53f3e66e7637a46904f95bb7c99d535531ece1496ba637b16fdd
2026-12-03 16:00:45 UTC  CROP  X02 X02_c01.jpg scan_box=1304,883,1390,943 size=700x488 on=G02
2026-12-03 16:01:59 UTC  APPLY  places=8 changed=5 page_sha256=7f30ca954adf93b564f0e8b19574a5b700d8c210ee23a96b8a9816b31a5b0810 answers_sha256=43eb2f32374f50a90186d5c3cca79d9f0af3b7514753fd6ee3ebb4631989a8a2 unknown_commands=0
2026-12-03 16:01:59 UTC  DONE  all conditions hold
```
