# How the run worked: Q157x2_10_157-2_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_10_157-2_049

Page: cote 157-2, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:59:37 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=19
2026-12-03 17:00:28 UTC  CROP  P01 P01_c01.jpg scan_box=501,102,629,171 size=700x377
2026-12-03 17:00:28 UTC  CROP  P02 P02_c01.jpg scan_box=1464,107,1631,185 size=700x327
2026-12-03 17:00:28 UTC  CROP  P05 P05_c01.jpg scan_box=1011,336,1278,427 size=700x239
2026-12-03 17:00:28 UTC  CROP  P05 P05_c02.jpg scan_box=712,330,934,421 size=700x287
2026-12-03 17:00:28 UTC  CROP  P07 P07_c01.jpg scan_box=590,453,1277,538 size=700x87
2026-12-03 17:00:28 UTC  CROP  P12 P12_c01.jpg scan_box=174,1155,446,1245 size=700x232
2026-12-03 17:00:29 UTC  CROP  P16 P16_c01.jpg scan_box=1057,1645,1158,1732 size=700x603
2026-12-03 17:00:29 UTC  CROP  P17 P17_c01.jpg scan_box=663,1843,1078,1980 size=700x231
2026-12-03 17:00:29 UTC  CROP  P17 P17_c02.jpg scan_box=1165,2017,1364,2137 size=700x422
2026-12-03 17:01:28 UTC  CROP  P03 P03_c01.jpg scan_box=524,189,639,252 size=700x383
2026-12-03 17:01:42 UTC  READINGS  places=7 letters=7 seen_sha256=d218d019f3318ea1d720858ebe2744617c12570f3cb2c9268da1c7d01417010c
2026-12-03 17:02:31 UTC  CROP  X01 X01_c01.jpg scan_box=217,906,306,957 size=700x401 on=G02
2026-12-03 17:02:31 UTC  CROP-REFUSED  P17 used=11 cap=10
2026-12-03 17:03:42 UTC  APPLY  places=7 changed=5 page_sha256=ecd5c2d97e6f2ae2ceafe91b1409f1cf0a61bd7b587da6fb6588be251cd15085 answers_sha256=9c2fc193c026c33c818e5a4a2afb79193d9d992960d5a8981d0458a31cdcf048 unknown_commands=1
2026-12-03 17:03:42 UTC  DONE  all conditions hold
2026-12-03 17:04:48 UTC  DONE  all conditions hold
2026-12-03 17:20:45 UTC  DONE  all conditions hold
```
