# How the run worked: Q157x5_19_157-5_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_19_157-5_096

Page: cote 157-5, scan 96. Written by tools/done.py from out/progress.log, 2026-12-03 15:40:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:36 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=22
2026-12-03 15:35:39 UTC  CROP  P01 P01_c01.jpg scan_box=393,86,1009,182 size=700x109
2026-12-03 15:35:39 UTC  CROP  P02 P02_c01.jpg scan_box=1017,65,1302,191 size=700x309
2026-12-03 15:35:40 UTC  CROP  P03 P03_c01.jpg scan_box=734,318,954,414 size=700x305
2026-12-03 15:35:40 UTC  CROP  P09 P09_c01.jpg scan_box=824,662,1501,939 size=700x286
2026-12-03 15:35:40 UTC  CROP  P09 P09_c02.jpg scan_box=489,980,1302,1171 size=700x164
2026-12-03 15:35:41 UTC  CROP  P10 P10_c01.jpg scan_box=605,1160,740,1264 size=700x539
2026-12-03 15:35:41 UTC  CROP  P11 P11_c01.jpg scan_box=808,1145,992,1252 size=700x407
2026-12-03 15:35:41 UTC  CROP  P12 P12_c01.jpg scan_box=518,1441,733,1554 size=700x368 on=G03
2026-12-03 15:35:41 UTC  CROP  P15 P15_c01.jpg scan_box=511,1659,810,1828 size=700x396
2026-12-03 15:35:41 UTC  CROP  P18 P18_c01.jpg scan_box=722,1845,985,1967 size=700x325
2026-12-03 15:35:42 UTC  CROP  P19 P19_c01.jpg scan_box=307,1992,431,2083 size=700x514
2026-12-03 15:35:42 UTC  CROP  P20 P20_c01.jpg scan_box=268,2076,531,2178 size=700x271
2026-12-03 15:35:42 UTC  CROP  P22 P22_c01.jpg scan_box=953,2156,1209,2269 size=700x309
2026-12-03 15:35:43 UTC  CROP  P23 P23_c01.jpg scan_box=1256,156,1665,326 size=700x291 on=G01
2026-12-03 15:35:43 UTC  CROP  P24 P24_c01.jpg scan_box=16,1536,252,1822 size=578x700 on=G03
2026-12-03 15:37:01 UTC  CROP  P19 P19_c02.jpg scan_box=1239,1881,1490,1987 size=700x296
2026-12-03 15:37:26 UTC  READINGS  places=14 letters=14 seen_sha256=7d56bd2ce606ca20d463fd39d0bcc57e8d0d6998cc746c22bbb80e96234d7202
2026-12-03 15:38:39 UTC  CROP  P09 P09_c03.jpg scan_box=237,969,620,1113 size=700x263 on=G03
2026-12-03 15:40:18 UTC  APPLY  places=14 changed=10 page_sha256=9fe32aa4c0f5698f0caaf5ccd0d41e522746a02c6c407108731200d52d38fb4c answers_sha256=a926028d8e5b772fb3875b799588d82e829de96701463b8fcd601f8c2b39b71b unknown_commands=0
2026-12-03 15:40:18 UTC  DONE  all conditions hold
```
