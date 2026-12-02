# How the run worked: Q118_01_118_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_01_118_012

Page: cote 118, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 20:03:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:52:48 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=9
2026-12-02 19:53:37 UTC  CROP  P01 P01_c01.jpg scan_box=99,10,340,134 size=700x360
2026-12-02 19:53:37 UTC  CROP  P01 P01_c02.jpg scan_box=294,133,527,281 size=700x445
2026-12-02 19:53:38 UTC  CROP  P02 P02_c01.jpg scan_box=415,414,625,573 size=700x530
2026-12-02 19:53:38 UTC  CROP  P04 P04_c01.jpg scan_box=594,551,734,625 size=700x370 on=G02
2026-12-02 19:53:39 UTC  CROP  P06 P06_c01.jpg scan_box=770,594,889,653 size=700x347 on=G02
2026-12-02 19:53:39 UTC  CROP  P07 P07_c01.jpg scan_box=283,862,959,1175 size=700x324 on=page.jpg
2026-12-02 19:53:40 UTC  CROP  P07 P07_c02.jpg scan_box=925,874,1592,1162 size=700x302 on=page.jpg
2026-12-02 19:53:40 UTC  CROP  P07 P07_c03.jpg scan_box=371,1303,806,1445 size=700x229 on=G03
2026-12-02 19:53:41 UTC  CROP  P07 P07_c04.jpg scan_box=1309,1270,1722,1458 size=700x319 on=G03
2026-12-02 19:53:41 UTC  CROP  P07 P07_c05.jpg scan_box=815,1307,970,1431 size=700x560 on=G03
2026-12-02 19:53:42 UTC  CROP  P08 P08_c01.jpg scan_box=167,1625,528,1790 size=700x320 on=G03
2026-12-02 19:53:42 UTC  CROP  P09 P09_c01.jpg scan_box=1066,1603,1473,1776 size=700x298 on=G03
2026-12-02 19:53:42 UTC  CROP  P11 P11_c01.jpg scan_box=863,2160,1328,2439 size=700x420 on=G04
2026-12-02 19:53:43 UTC  CROP  P11 P11_c02.jpg scan_box=1296,2146,1759,2429 size=700x428 on=G04
2026-12-02 19:54:44 UTC  READINGS  places=8 letters=14 seen_sha256=d8422d42927cfdf4fd76aed9009b091983a7121405939e604919dade64f52523
2026-12-02 19:55:40 UTC  CROP  X01 X01_c01.jpg scan_box=225,1402,400,1476 size=700x296 on=G03
2026-12-02 19:57:07 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 19:57:08 UTC  APPLY  places=8 changed=9 page_sha256=736857a5a7251e394ff9b083c1d6cd4ffcedefe0de6d6558f1f4c8178585f49c answers_sha256=e4bf38d40359666be867faaf5b0d3b2004278a6ceb4806b76f7e57907b2a602f unknown_commands=0
2026-12-02 19:57:08 UTC  DONE  all conditions hold
2026-12-02 20:03:57 UTC  DONE  all conditions hold
```
