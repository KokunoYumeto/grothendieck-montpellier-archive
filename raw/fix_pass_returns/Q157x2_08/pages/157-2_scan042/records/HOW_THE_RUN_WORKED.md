# How the run worked: Q157x2_08_157-2_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_08_157-2_042

Page: cote 157-2, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 16:10:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:03:20 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=22
2026-12-03 16:04:33 UTC  CROP  P02 P02_c01.jpg scan_box=1415,114,1677,200 size=700x230
2026-12-03 16:04:33 UTC  CROP  P07 P07_c01.jpg scan_box=1400,428,1580,500 size=700x280
2026-12-03 16:04:33 UTC  CROP  P08 P08_c01.jpg scan_box=899,591,1466,689 size=700x121
2026-12-03 16:04:34 UTC  CROP  P10 P10_c01.jpg scan_box=773,690,1255,829 size=700x202
2026-12-03 16:04:34 UTC  CROP  P12 P12_c01.jpg scan_box=692,906,1107,1007 size=700x170
2026-12-03 16:04:34 UTC  CROP  P14 P14_c01.jpg scan_box=1276,973,1360,1037 size=700x533
2026-12-03 16:04:35 UTC  CROP  P15 P15_c01.jpg scan_box=517,1239,627,1304 size=700x414
2026-12-03 16:04:35 UTC  CROP  P22 P22_c01.jpg scan_box=464,2086,842,2220 size=700x248
2026-12-03 16:04:35 UTC  CROP  P22 P22_c02.jpg scan_box=958,2099,1239,2302 size=700x506
2026-12-03 16:04:35 UTC  CROP  P22 P22_c03.jpg scan_box=1425,2173,1635,2281 size=700x360
2026-12-03 16:04:35 UTC  CROP  X01 X01_c01.jpg scan_box=825,1627,1043,1803 size=700x565 on=G04
2026-12-03 16:05:58 UTC  READINGS  places=8 letters=8 seen_sha256=130b3603e0362755b63180e489fa0a60e323451248ca10bbee8fac76cc8d47ef
2026-12-03 16:09:53 UTC  APPLY  places=8 changed=6 page_sha256=36f45fe40595e83ae6ce726ac91365f81197bce5fe34c67b2d3fe67fafa76522 answers_sha256=b932611543a8459719b7d4b9288127185f4a84c5ff26e1f751097192d3eb2f2a unknown_commands=0
2026-12-03 16:09:53 UTC  DONE  all conditions hold
2026-12-03 16:10:31 UTC  DONE  all conditions hold
```
