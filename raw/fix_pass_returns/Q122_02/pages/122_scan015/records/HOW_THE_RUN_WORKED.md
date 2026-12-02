# How the run worked: Q122_02_122_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_02_122_015

Page: cote 122, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:13:58 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=11
2026-12-02 12:15:50 UTC  CROP  P01 P01_c01.jpg scan_box=695,107,887,168 size=700x222
2026-12-02 12:15:51 UTC  CROP  P02 P02_c01.jpg scan_box=278,279,526,330 size=700x144
2026-12-02 12:15:51 UTC  CROP  P03 P03_c01.jpg scan_box=334,396,574,485 size=700x260
2026-12-02 12:15:51 UTC  CROP  P04 P04_c01.jpg scan_box=349,480,635,536 size=700x137
2026-12-02 12:15:51 UTC  CROP  P06 P06_c01.jpg scan_box=1024,596,1152,647 size=700x279
2026-12-02 12:15:52 UTC  CROP  P07 P07_c01.jpg scan_box=1034,677,1395,776 size=700x192
2026-12-02 12:15:52 UTC  CROP  P08 P08_c01.jpg scan_box=284,805,533,884 size=700x222
2026-12-02 12:15:52 UTC  CROP  P09 P09_c01.jpg scan_box=1180,918,1520,967 size=700x101
2026-12-02 12:15:52 UTC  CROP  P10 P10_c01.jpg scan_box=295,1037,584,1127 size=700x218
2026-12-02 12:15:53 UTC  CROP  P11 P11_c01.jpg scan_box=412,1535,462,1598 size=556x700
2026-12-02 12:15:53 UTC  CROP  P11 P11_c02.jpg scan_box=713,1529,764,1584 size=649x700
2026-12-02 12:15:53 UTC  CROP  P11 P11_c03.jpg scan_box=1086,1488,1153,1554 size=700x690
2026-12-02 12:15:53 UTC  CROP  P11 P11_c04.jpg scan_box=737,1325,794,1406 size=493x700
2026-12-02 12:15:54 UTC  CROP  P11 P11_c05.jpg scan_box=864,1528,969,1581 size=700x353
2026-12-02 12:17:18 UTC  READINGS  places=11 letters=20 seen_sha256=61eb32dae611113d12192c5365c7821b5117a16b2464dc0fb249e64578e65548
2026-12-02 12:26:07 UTC  APPLY  places=11 changed=6 page_sha256=8729aa227d61595131a7c88b40bdf01a6a1d3eacab7b11a62cbcab50a20b716d answers_sha256=81dd385bfb8792d246be51043711db694113168a4f12766643270a5f94fe5afb unknown_commands=0
2026-12-02 12:26:07 UTC  DONE  all conditions hold
2026-12-02 13:02:04 UTC  DONE  all conditions hold
```
