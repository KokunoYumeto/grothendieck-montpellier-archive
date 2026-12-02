# How the run worked: Q10s_11_10_152

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_11_10_152

Page: cote 10, scan 152. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:45 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=9
2026-12-02 15:47:22 UTC  CROP  P01 P01_c01.jpg scan_box=252,137,333,193 size=700x484
2026-12-02 15:47:22 UTC  CROP  P04 P04_c01.jpg scan_box=250,315,548,375 size=700x141
2026-12-02 15:47:23 UTC  CROP  P05 P05_c01.jpg scan_box=622,300,833,364 size=700x212
2026-12-02 15:47:23 UTC  CROP  P06 P06_c01.jpg scan_box=250,371,884,457 size=700x95 on=G02
2026-12-02 15:47:23 UTC  CROP  P06 P06_c02.jpg scan_box=946,367,1372,457 size=700x148 on=G02
2026-12-02 15:47:23 UTC  CROP  P07 P07_c01.jpg scan_box=91,582,400,718 size=700x308
2026-12-02 15:47:23 UTC  CROP  P07 P07_c02.jpg scan_box=152,781,346,1060 size=487x700
2026-12-02 15:47:23 UTC  CROP  P07 P07_c03.jpg scan_box=63,1094,578,1360 size=700x362
2026-12-02 15:47:24 UTC  CROP  P07 P07_c04.jpg scan_box=23,1379,533,1718 size=700x465
2026-12-02 15:47:24 UTC  CROP  P11 P11_c01.jpg scan_box=859,2028,980,2130 size=700x590 on=page.jpg
2026-12-02 15:48:30 UTC  READINGS  places=6 letters=8 seen_sha256=704fd3882eda4d3599ef5404f38237c3857d8d8838cec0a1075dfe65e775dc79
2026-12-02 15:49:42 UTC  APPLY  places=6 changed=5 page_sha256=cb0b429a9de4e5ce157bb51fb6b5f09b31984d2c2aae3f05441392bcff197365 answers_sha256=3e7393bebed9fde33f8bcd1fe436098e34587814f17d502933fd1fea1ba1a918 unknown_commands=0
2026-12-02 15:49:42 UTC  DONE  all conditions hold
```
