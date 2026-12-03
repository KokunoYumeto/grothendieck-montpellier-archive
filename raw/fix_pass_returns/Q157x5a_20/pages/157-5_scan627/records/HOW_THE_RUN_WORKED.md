# How the run worked: Q157x5a_20_157-5_627

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_20_157-5_627

Page: cote 157-5, scan 627. Written by tools/done.py from out/progress.log, 2026-12-03 18:42:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 2 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:38:41 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=10
2026-12-03 18:39:30 UTC  CROP  P01 P01_c01.jpg scan_box=580,273,824,421 size=700x425
2026-12-03 18:39:31 UTC  CROP  P01 P01_c02.jpg scan_box=993,515,1304,624 size=700x245
2026-12-03 18:39:31 UTC  CROP  P03 P03_c01.jpg scan_box=477,1510,826,1767 size=700x515
2026-12-03 18:39:32 UTC  CROP  P03 P03_c02.jpg scan_box=1153,1565,1310,1656 size=700x406
2026-12-03 18:39:32 UTC  CROP  P03 P03_c03.jpg scan_box=881,1659,999,1734 size=700x445
2026-12-03 18:39:32 UTC  CROP  P05 P05_c01.jpg scan_box=592,1890,912,1996 size=700x232
2026-12-03 18:39:33 UTC  CROP  P06 P06_c01.jpg scan_box=929,2041,1115,2117 size=700x286
2026-12-03 18:39:33 UTC  CROP  P08 P08_c01.jpg scan_box=1320,1999,1446,2097 size=700x544
2026-12-03 18:39:34 UTC  CROP  P10 P10_c01.jpg scan_box=1408,2145,1661,2242 size=700x268
2026-12-03 18:40:52 UTC  READINGS  places=6 letters=6 seen_sha256=647d98bdc4434f9c8f326753e94a2b4d2d0d263f5c9798044fafe23695fdb7c9
2026-12-03 18:41:55 UTC  CROP-REFUSED  P03 used=9 cap=9
2026-12-03 18:41:55 UTC  CROP-REFUSED  P05 used=9 cap=9
2026-12-03 18:42:34 UTC  APPLY  places=6 changed=3 page_sha256=af5ae519a6084728f162423441108def2c271a4d85b9da7fc93d118ffef0b698 answers_sha256=a435172106a441384fab3781f657258e9cbec7e79136ce8a9414ae672adfc88a unknown_commands=0
2026-12-03 18:42:34 UTC  DONE  all conditions hold
```
