# How the run worked: Q157x4_59_157-4_297

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_59_157-4_297

Page: cote 157-4, scan 297. Written by tools/done.py from out/progress.log, 2026-12-03 19:19:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:08:41 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=15
2026-12-03 19:09:24 UTC  CROP  P01 P01_c01.jpg scan_box=735,25,827,85 size=700x457 on=G01
2026-12-03 19:09:24 UTC  CROP  P02 P02_c01.jpg scan_box=239,144,911,236 size=700x96 on=G01
2026-12-03 19:09:24 UTC  CROP  P04 P04_c01.jpg scan_box=650,445,870,525 size=700x255 on=G02
2026-12-03 19:09:25 UTC  CROP  P05 P05_c01.jpg scan_box=583,555,752,677 size=700x505 on=G02
2026-12-03 19:09:25 UTC  CROP  P07 P07_c01.jpg scan_box=675,744,920,833 size=700x254 on=G03
2026-12-03 19:09:25 UTC  CROP  P07 P07_c02.jpg scan_box=655,828,1011,953 size=700x246 on=G03
2026-12-03 19:09:25 UTC  CROP  P10 P10_c01.jpg scan_box=878,1365,1009,1433 size=700x363 on=G03
2026-12-03 19:10:10 UTC  CROP  P07 P07_c03.jpg scan_box=740,888,809,949 size=700x619 on=G03
2026-12-03 19:10:10 UTC  CROP  P07 P07_c04.jpg scan_box=767,741,837,799 size=700x580 on=G03
2026-12-03 19:10:33 UTC  READINGS  places=6 letters=6 seen_sha256=ea335d631ad8c6d2c42b6994a8d61438240a0bc97eddb83a59b9daf6e167451c
2026-12-03 19:11:53 UTC  APPLY  places=6 changed=6 page_sha256=c743cd844ba18dd237cbb50a6de07a32a3a9a7be32a522211220352820e456d9 answers_sha256=a626508c58a49014af705c433d2019f4ed03bb30bb20330b898ea68c4ef29948 unknown_commands=0
2026-12-03 19:11:53 UTC  DONE  all conditions hold
2026-12-03 19:19:10 UTC  DONE  all conditions hold
```
