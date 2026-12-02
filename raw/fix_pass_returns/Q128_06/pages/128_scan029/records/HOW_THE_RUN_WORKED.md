# How the run worked: Q128_06_128_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_06_128_029

Page: cote 128, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 11:57:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:58 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=22
2026-12-02 11:43:59 UTC  CROP  P01 P01_c01.jpg scan_box=296,68,495,137 size=700x243
2026-12-02 11:43:59 UTC  CROP  P01 P01_c02.jpg scan_box=553,65,894,165 size=700x205
2026-12-02 11:43:59 UTC  CROP  P02 P02_c01.jpg scan_box=534,182,734,246 size=700x224
2026-12-02 11:43:59 UTC  CROP  P02 P02_c02.jpg scan_box=773,185,1056,256 size=700x176
2026-12-02 11:43:59 UTC  CROP  P02 P02_c03.jpg scan_box=1085,190,1499,272 size=700x139
2026-12-02 11:44:00 UTC  CROP  P02 P02_c04.jpg scan_box=739,270,1241,362 size=700x128
2026-12-02 11:44:00 UTC  CROP  P03 P03_c01.jpg scan_box=456,600,718,666 size=700x176
2026-12-02 11:44:00 UTC  CROP  P04 P04_c01.jpg scan_box=1110,603,1201,659 size=700x431
2026-12-02 11:44:00 UTC  CROP  P05 P05_c01.jpg scan_box=492,774,570,840 size=700x592
2026-12-02 11:44:00 UTC  CROP  P07 P07_c01.jpg scan_box=648,847,946,922 size=700x176
2026-12-02 11:44:01 UTC  CROP  P08 P08_c01.jpg scan_box=692,927,1141,1017 size=700x140
2026-12-02 11:44:01 UTC  CROP  P09 P09_c01.jpg scan_box=1181,1003,1384,1093 size=700x310
2026-12-02 11:44:01 UTC  CROP  P12 P12_c01.jpg scan_box=364,1319,448,1384 size=700x542
2026-12-02 11:44:01 UTC  CROP  P14 P14_c01.jpg scan_box=606,1474,924,1569 size=700x209
2026-12-02 11:44:01 UTC  CROP  P14 P14_c02.jpg scan_box=984,1460,1461,1570 size=700x161
2026-12-02 11:44:02 UTC  CROP  P15 P15_c01.jpg scan_box=621,1581,716,1654 size=700x538
2026-12-02 11:44:02 UTC  CROP  P18 P18_c01.jpg scan_box=803,1893,888,1979 size=692x700
2026-12-02 11:44:02 UTC  CROP  P19 P19_c01.jpg scan_box=473,1994,561,2045 size=700x406
2026-12-02 11:44:46 UTC  READINGS  places=14 letters=28 seen_sha256=51fac921b1aee3f0d7a9ec00a4f19d3bd1f2562d0edb4c88fad4e63d7e56c530
2026-12-02 11:46:13 UTC  CROP  X01 X01_c01.jpg scan_box=1569,1878,1669,1952 size=700x518 on=G05
2026-12-02 11:47:14 UTC  APPLY  places=14 changed=2 page_sha256=7093fc62656e414e6b5014d3c5be630c1e4a626ee652283d96b61cddb91af8cd answers_sha256=171528f4f482dac51536c8042cf48968160a7d3e6fa947ca310566f50fb374a3 unknown_commands=0
2026-12-02 11:47:14 UTC  DONE  all conditions hold
2026-12-02 11:57:54 UTC  DONE  all conditions hold
```
