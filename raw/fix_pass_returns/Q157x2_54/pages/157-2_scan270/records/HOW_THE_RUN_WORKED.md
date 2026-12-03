# How the run worked: Q157x2_54_157-2_270

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_54_157-2_270

Page: cote 157-2, scan 270. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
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
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:56 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=27
2026-12-03 15:47:23 UTC  CROP  P04 P04_c01.jpg scan_box=1229,318,1572,375 size=700x116
2026-12-03 15:47:24 UTC  CROP  P07 P07_c01.jpg scan_box=1255,717,1353,782 size=700x464
2026-12-03 15:47:24 UTC  CROP  P10 P10_c01.jpg scan_box=985,923,1184,981 size=700x204
2026-12-03 15:47:25 UTC  CROP  P15 P15_c01.jpg scan_box=520,1350,709,1429 size=700x293
2026-12-03 15:47:26 UTC  CROP  P17 P17_c01.jpg scan_box=296,1413,807,1502 size=700x122
2026-12-03 15:47:27 UTC  CROP  P20 P20_c01.jpg scan_box=1271,1807,1637,1927 size=700x230
2026-12-03 15:47:27 UTC  CROP  P22 P22_c01.jpg scan_box=345,2033,467,2102 size=700x396
2026-12-03 15:47:28 UTC  CROP  P23 P23_c01.jpg scan_box=341,2101,470,2178 size=700x418
2026-12-03 15:47:48 UTC  CROP  P28 P28_c01.jpg scan_box=3,932,677,1591 size=700x684 on=page.jpg
2026-12-03 15:47:48 UTC  CROP  P28 P28_c02.jpg scan_box=0,1411,590,2037 size=660x700 on=page.jpg
2026-12-03 15:49:08 UTC  READINGS  places=9 letters=9 seen_sha256=b1c515a0a77c22715347fb5459995fb5725f54cfc537102c735c3e7e0de36b25
2026-12-03 15:51:28 UTC  CROP  P28 P28_c03.jpg scan_box=129,1205,605,1689 size=688x700 on=G05
2026-12-03 15:51:29 UTC  CROP  X01 X01_c01.jpg scan_box=978,648,1059,704 size=700x484 on=G04
2026-12-03 15:52:51 UTC  APPLY  places=9 changed=8 page_sha256=c519573439030dd4623f9524408ae9f726847e5e8832c54416575c3048b4c5b0 answers_sha256=62235ce43f8770d0528b213c00c66f249dc9df7e8bd700d2cdd7f648d1864ba0 unknown_commands=0
2026-12-03 15:52:52 UTC  DONE  all conditions hold
```
