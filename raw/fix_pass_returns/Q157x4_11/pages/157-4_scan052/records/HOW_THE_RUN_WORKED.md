# How the run worked: Q157x4_11_157-4_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_11_157-4_052

Page: cote 157-4, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:55:22 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=18
2026-12-03 16:56:30 UTC  CROP  P01 P01_c01.jpg scan_box=616,32,783,170 size=700x578
2026-12-03 16:56:30 UTC  CROP  P02 P02_c01.jpg scan_box=881,232,1355,310 size=700x115
2026-12-03 16:56:31 UTC  CROP  P05 P05_c01.jpg scan_box=1462,593,1641,707 size=700x446
2026-12-03 16:56:31 UTC  CROP  P08 P08_c01.jpg scan_box=1047,1088,1469,1178 size=700x149
2026-12-03 16:56:31 UTC  CROP  P13 P13_c01.jpg scan_box=459,1822,565,1983 size=461x700
2026-12-03 16:56:31 UTC  CROP  P13 P13_c02.jpg scan_box=1025,1796,1134,1937 size=541x700
2026-12-03 16:56:32 UTC  CROP  P14 P14_c01.jpg scan_box=575,1968,695,2074 size=700x618
2026-12-03 16:56:32 UTC  CROP  P15 P15_c01.jpg scan_box=798,1958,964,2051 size=700x392
2026-12-03 16:56:32 UTC  CROP  P16 P16_c01.jpg scan_box=381,2130,493,2255 size=627x700
2026-12-03 16:56:32 UTC  CROP  P16 P16_c02.jpg scan_box=810,2086,918,2231 size=521x700
2026-12-03 16:56:33 UTC  CROP  P17 P17_c01.jpg scan_box=269,2255,466,2345 size=700x320
2026-12-03 16:57:40 UTC  READINGS  places=9 letters=9 seen_sha256=52501fb1a6dd30cd233fa7a4c1568d1fb1f4159e3031def326e547cfc55ffcdc
2026-12-03 16:59:05 UTC  CROP  P13 P13_c03.jpg scan_box=557,1828,723,1895 size=700x283
2026-12-03 16:59:05 UTC  CROP  P12 P12_c01.jpg scan_box=975,1694,1449,1763 size=700x102 on=G04
2026-12-03 17:01:24 UTC  APPLY  places=9 changed=7 page_sha256=9620f3fc3ca2fdd8a263be3670d0810dc599089788b611f88ec3875d17abde92 answers_sha256=dc2c63ac6f52a5767a684a38fc10b19535551afc13cd3ac3d3514c3480db8a4a unknown_commands=0
2026-12-03 17:01:24 UTC  DONE  all conditions hold
2026-12-03 17:20:56 UTC  DONE  all conditions hold
```
