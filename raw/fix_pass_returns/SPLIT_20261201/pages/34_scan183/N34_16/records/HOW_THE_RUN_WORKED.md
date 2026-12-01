# How the run worked: N34_16_34_183

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_16_34_183

Page: cote 34, scan 183. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:59:56 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=14
2026-12-01 18:00:44 UTC  CROP  P01 P01_c01.jpg scan_box=167,13,450,79 size=700x163
2026-12-01 18:00:45 UTC  CROP  P04 P04_c01.jpg scan_box=778,283,887,347 size=700x411
2026-12-01 18:00:45 UTC  CROP  P10 P10_c01.jpg scan_box=518,500,567,548 size=700x686
2026-12-01 18:00:45 UTC  CROP  P14 P14_c01.jpg scan_box=727,635,960,703 size=700x204
2026-12-01 18:00:45 UTC  CROP  P20 P20_c01.jpg scan_box=370,830,508,891 size=700x309
2026-12-01 18:00:45 UTC  CROP  P21 P21_c01.jpg scan_box=624,813,848,885 size=700x225
2026-12-01 18:00:46 UTC  CROP  P33 P33_c01.jpg scan_box=347,1816,436,1900 size=700x661
2026-12-01 18:00:46 UTC  CROP  P36 P36_c01.jpg scan_box=1412,1859,1589,1948 size=700x352
2026-12-01 18:00:46 UTC  CROP  P37 P37_c01.jpg scan_box=875,1954,1205,2018 size=700x136
2026-12-01 18:00:46 UTC  CROP  P38 P38_c01.jpg scan_box=356,2026,421,2089 size=700x678
2026-12-01 18:00:47 UTC  CROP  P39 P39_c01.jpg scan_box=686,1991,911,2062 size=700x221
2026-12-01 18:00:47 UTC  CROP  P41 P41_c01.jpg scan_box=1527,15,1661,95 size=700x418 on=page.jpg
2026-12-01 18:01:08 UTC  READINGS  places=12 letters=24 seen_sha256=6b04922abf409985fbdb1bc6ed02a7783ea09527f1466b98b1c58e61ba1a2a6a
2026-12-01 18:02:09 UTC  CROP  P41 P41_c02.jpg scan_box=432,12,1017,96 size=700x101 on=G01
2026-12-01 18:02:09 UTC  CROP  P04 P04_c02.jpg scan_box=1422,297,1595,364 size=700x271
2026-12-01 18:03:12 UTC  APPLY  places=12 changed=3 page_sha256=0c9a87750cefd1b1e32417345a86743fcb1924bfb54b748619db9ea2b1d84c18 answers_sha256=2e458b8753863279f94078b040966f9f69238e01e3a946e0734ec02c94a29a58 unknown_commands=0
2026-12-01 18:03:12 UTC  DONE  all conditions hold
2026-12-01 18:26:20 UTC  DONE  all conditions hold
```
