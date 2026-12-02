# How the run worked: Q101_03_101_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_03_101_018

Page: cote 101, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:06 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=13
2026-12-02 11:39:29 UTC  CROP  P01 P01_c01.jpg scan_box=573,34,673,116 size=700x574
2026-12-02 11:39:29 UTC  CROP  P04 P04_c01.jpg scan_box=927,255,1402,323 size=700x100
2026-12-02 11:39:29 UTC  CROP  P05 P05_c01.jpg scan_box=1573,272,1697,342 size=700x395
2026-12-02 11:39:29 UTC  CROP  P06 P06_c01.jpg scan_box=227,373,300,431 size=700x556
2026-12-02 11:39:30 UTC  CROP  P07 P07_c01.jpg scan_box=915,322,1558,379 size=700x62
2026-12-02 11:39:30 UTC  CROP  P09 P09_c01.jpg scan_box=1478,449,1727,589 size=700x394
2026-12-02 11:39:30 UTC  CROP  P10 P10_c01.jpg scan_box=1000,595,1263,689 size=700x250 on=G02
2026-12-02 11:39:30 UTC  CROP  P11 P11_c01.jpg scan_box=369,1007,812,1071 size=700x101
2026-12-02 11:39:30 UTC  CROP  P14 P14_c01.jpg scan_box=12,1338,110,1421 size=700x593
2026-12-02 11:39:30 UTC  CROP  P14 P14_c02.jpg scan_box=37,579,195,693 size=700x505
2026-12-02 11:41:00 UTC  READINGS  places=9 letters=16 seen_sha256=22e46b729e5b9e5d769ea479baad10418015ca1938b14517db83e2b2588b4238
2026-12-02 11:43:18 UTC  CROP  P09 P09_c02.jpg scan_box=230,531,293,610 size=558x700
2026-12-02 11:44:44 UTC  APPLY  places=9 changed=5 page_sha256=3604c613494591e1238aa521875e5c4b9e325ad733e23359f167cdf1633d6d53 answers_sha256=8e1e2b53aee195c6c4c70b894f058f17d101d34e7223445c1a6db68765341e5e unknown_commands=0
2026-12-02 11:44:44 UTC  DONE  all conditions hold
2026-12-02 12:14:23 UTC  DONE  all conditions hold
```
