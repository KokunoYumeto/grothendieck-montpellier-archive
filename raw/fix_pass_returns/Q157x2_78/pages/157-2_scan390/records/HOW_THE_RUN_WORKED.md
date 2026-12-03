# How the run worked: Q157x2_78_157-2_390

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_78_157-2_390

Page: cote 157-2, scan 390. Written by tools/done.py from out/progress.log, 2026-12-03 16:22:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:07:28 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=17
2026-12-03 16:08:43 UTC  CROP  P01 P01_c01.jpg scan_box=700,87,813,158 size=700x440
2026-12-03 16:08:43 UTC  CROP  P05 P05_c01.jpg scan_box=221,369,422,470 size=700x352
2026-12-03 16:08:43 UTC  CROP  P07 P07_c01.jpg scan_box=322,487,491,577 size=700x373
2026-12-03 16:08:43 UTC  CROP  P09 P09_c01.jpg scan_box=501,1051,676,1158 size=700x428
2026-12-03 16:08:44 UTC  CROP  P09 P09_c02.jpg scan_box=737,1067,916,1184 size=700x458
2026-12-03 16:08:44 UTC  CROP  P11 P11_c01.jpg scan_box=1131,1292,1342,1396 size=700x345
2026-12-03 16:08:44 UTC  CROP  P12 P12_c01.jpg scan_box=1223,1420,1601,1517 size=700x180
2026-12-03 16:08:44 UTC  CROP  P17 P17_c01.jpg scan_box=565,2139,813,2249 size=700x310
2026-12-03 16:08:45 UTC  CROP  P17 P17_c02.jpg scan_box=613,2240,884,2344 size=700x269
2026-12-03 16:08:45 UTC  CROP  P17 P17_c03.jpg scan_box=892,2245,1087,2332 size=700x312
2026-12-03 16:10:25 UTC  READINGS  places=7 letters=7 seen_sha256=8d4b507ae881fdbfd3b7529042bf202489805aff2565c22f4c3d3951c6d7896e
2026-12-03 16:11:49 UTC  CROP  X01 X01_c01.jpg scan_box=1402,1262,1516,1323 size=700x375 on=G03
2026-12-03 16:12:43 UTC  APPLY  places=7 changed=6 page_sha256=f7cb3cbd63c625aa78337f313c59779789a27702c775c567c8a505fbbc6b7b49 answers_sha256=3124ba81b59dca2229a355ff15ae0f672706a4f34fe22123c695a3cfd5ff46f7 unknown_commands=0
2026-12-03 16:12:43 UTC  DONE  all conditions hold
2026-12-03 16:22:54 UTC  DONE  all conditions hold
```
