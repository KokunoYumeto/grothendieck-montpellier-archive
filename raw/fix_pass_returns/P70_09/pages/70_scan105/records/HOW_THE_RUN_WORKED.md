# How the run worked: P70_09_70_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_09_70_105

Page: cote 70, scan 105. Written by tools/done.py from out/progress.log, 2026-12-02 08:28:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:13:48 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=5
2026-12-02 08:15:17 UTC  CROP  P01 P01_c01.jpg scan_box=151,33,643,182 size=700x212
2026-12-02 08:15:17 UTC  CROP  P01 P01_c02.jpg scan_box=675,54,1036,207 size=700x297
2026-12-02 08:15:17 UTC  CROP  P02 P02_c01.jpg scan_box=146,240,676,370 size=700x172 on=G01
2026-12-02 08:15:17 UTC  CROP  P02 P02_c02.jpg scan_box=681,251,1123,420 size=700x268 on=page.jpg
2026-12-02 08:15:17 UTC  CROP  P03 P03_c01.jpg scan_box=414,451,746,595 size=700x304 on=G02
2026-12-02 08:15:17 UTC  CROP  P03 P03_c02.jpg scan_box=754,487,1081,622 size=700x289 on=G02
2026-12-02 08:15:18 UTC  CROP  P04 P04_c01.jpg scan_box=99,477,370,850 size=509x700 on=G02
2026-12-02 08:15:18 UTC  CROP  P05 P05_c01.jpg scan_box=490,746,882,893 size=700x262 on=G02
2026-12-02 08:15:18 UTC  CROP  P05 P05_c02.jpg scan_box=250,878,559,975 size=700x220 on=G02
2026-12-02 08:15:18 UTC  CROP  P06 P06_c01.jpg scan_box=52,161,119,550 size=121x700
2026-12-02 08:15:18 UTC  CROP  P06 P06_c02.jpg scan_box=42,517,119,928 size=131x700
2026-12-02 08:15:19 UTC  CROP  P06 P06_c03.jpg scan_box=50,903,153,1295 size=184x700
2026-12-02 08:17:11 UTC  READINGS  places=6 letters=12 seen_sha256=e4d0a4a251972eb6be856f68989298bb6d3b491a35569819ae799aafa55084f3
2026-12-02 08:21:28 UTC  APPLY  places=6 changed=3 page_sha256=0acd8269b7222e23cab49f80f641e0b478e434b933c1c8db44d989eac26f7625 answers_sha256=40a80c19eca6305bf91a3310016f47ae853c85d6563ec2034c59ff4bd1215653 unknown_commands=0
2026-12-02 08:21:28 UTC  DONE  all conditions hold
2026-12-02 08:28:51 UTC  DONE  all conditions hold
```
