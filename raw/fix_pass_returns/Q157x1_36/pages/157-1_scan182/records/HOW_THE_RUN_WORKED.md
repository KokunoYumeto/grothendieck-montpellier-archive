# How the run worked: Q157x1_36_157-1_182

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_36_157-1_182

Page: cote 157-1, scan 182. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P16 (none (G03 x0.83)).

## The log

```
2026-12-03 15:20:18 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=25
2026-12-03 15:21:37 UTC  CROP  P03 P03_c01.jpg scan_box=732,215,984,287 size=700x200 on=G01
2026-12-03 15:21:38 UTC  CROP  P04 P04_c01.jpg scan_box=227,441,379,532 size=700x419 on=G01
2026-12-03 15:21:38 UTC  CROP  P06 P06_c01.jpg scan_box=199,746,602,808 size=700x108 on=G02
2026-12-03 15:21:38 UTC  CROP  P09 P09_c01.jpg scan_box=502,911,912,1032 size=700x207 on=G02
2026-12-03 15:21:39 UTC  CROP  P10 P10_c01.jpg scan_box=219,1019,700,1131 size=700x163 on=G02
2026-12-03 15:21:39 UTC  CROP  P12 P12_c01.jpg scan_box=1080,1096,1391,1193 size=700x218 on=G02
2026-12-03 15:21:39 UTC  CROP  P15 P15_c01.jpg scan_box=367,1549,894,1697 size=700x197 on=G03
2026-12-03 15:21:39 UTC  CROP  P18 P18_c01.jpg scan_box=859,1639,1075,1734 size=700x308 on=G04
2026-12-03 15:21:39 UTC  CROP  P23 P23_c01.jpg scan_box=236,1766,392,1863 size=700x435 on=G04
2026-12-03 15:21:40 UTC  CROP  P25 P25_c01.jpg scan_box=1010,1945,1614,2061 size=700x134 on=G05
2026-12-03 15:21:40 UTC  CROP  P25 P25_c02.jpg scan_box=1034,2044,1614,2165 size=700x146 on=G05
2026-12-03 15:21:40 UTC  CROP  P25 P25_c03.jpg scan_box=1201,2146,1643,2254 size=700x171 on=G05
2026-12-03 15:21:41 UTC  CROP  P25 P25_c04.jpg scan_box=838,2241,1623,2342 size=700x90 on=G05
2026-12-03 15:21:41 UTC  CROP  P26 P26_c01.jpg scan_box=91,2200,467,2325 size=700x233 on=G05
2026-12-03 15:23:22 UTC  READINGS  places=12 letters=12 seen_sha256=ea6388031e43a9b27c868a64aa77a7f08f2ba07811e417809598871b4cc82e4e
2026-12-03 15:27:08 UTC  APPLY  places=12 changed=10 page_sha256=13a9c379e2363e930ed56add6e41372522109c63d0073970e2c19870fed3b7ac answers_sha256=4ed8a5aff147d0bf92f2075dd55ed42253bdb54f03a1924c50148d5a39e59dba unknown_commands=0
2026-12-03 15:27:08 UTC  DONE  all conditions hold
```
