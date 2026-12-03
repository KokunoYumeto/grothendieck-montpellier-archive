# How the run worked: Q157x1_19_157-1_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_19_157-1_094

Page: cote 157-1, scan 94. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:25 UTC.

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
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:19:07 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=10
2026-12-03 18:19:50 UTC  CROP  P01 P01_c01.jpg scan_box=1093,266,1165,351 size=593x700
2026-12-03 18:19:50 UTC  CROP  P02 P02_c01.jpg scan_box=1362,268,1485,343 size=700x427
2026-12-03 18:19:50 UTC  CROP  P03 P03_c01.jpg scan_box=536,919,648,1017 size=700x612
2026-12-03 18:19:50 UTC  CROP  P04 P04_c01.jpg scan_box=743,1423,1174,1518 size=700x154
2026-12-03 18:19:50 UTC  CROP  P06 P06_c01.jpg scan_box=807,1584,943,1630 size=700x237
2026-12-03 18:19:51 UTC  CROP  P09 P09_c01.jpg scan_box=878,1729,1606,1840 size=700x107
2026-12-03 18:19:51 UTC  CROP  P10 P10_c01.jpg scan_box=857,1910,1217,2027 size=700x228
2026-12-03 18:19:51 UTC  CROP  P11 P11_c01.jpg scan_box=11,323,516,778 size=700x631 on=page.jpg
2026-12-03 18:19:51 UTC  CROP  P11 P11_c02.jpg scan_box=3,674,472,1178 size=651x700 on=page.jpg
2026-12-03 18:21:20 UTC  CROP  P09 P09_c02.jpg scan_box=1151,1733,1406,1827 size=700x258
2026-12-03 18:21:49 UTC  READINGS  places=8 letters=8 seen_sha256=ffda990655b0570499fc1d91daad2f328e1d6139485a526a997f20b7d0cc5b97
2026-12-03 18:24:25 UTC  APPLY  places=8 changed=6 page_sha256=157aaa55db6823a6d2cafbc0638a9661bf392f20c8e4bc7c3f2df745575bc2d6 answers_sha256=d069b0721a2561bf303575e93fc6f64647ce7fe553627a502f648179443c9d4a unknown_commands=0
2026-12-03 18:24:25 UTC  DONE  all conditions hold
```
