# How the run worked: Q132_01_132_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_01_132_004

Page: cote 132, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:48 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=33
2026-12-02 11:45:10 UTC  CROP  P01 P01_c01.jpg scan_box=16,49,422,266 size=700x374
2026-12-02 11:45:10 UTC  CROP  P01 P01_c02.jpg scan_box=429,125,1088,331 size=700x219
2026-12-02 11:45:11 UTC  CROP  P02 P02_c01.jpg scan_box=378,416,594,682 size=568x700 on=G02
2026-12-02 11:45:11 UTC  CROP  P15 P15_c01.jpg scan_box=913,1006,1193,1091 size=700x212
2026-12-02 11:45:11 UTC  CROP  P15 P15_c02.jpg scan_box=227,1078,436,1175 size=700x325
2026-12-02 11:45:11 UTC  CROP  P17 P17_c01.jpg scan_box=178,1317,338,1415 size=700x429
2026-12-02 11:45:12 UTC  CROP  P26 P26_c01.jpg scan_box=369,1873,477,1947 size=700x480
2026-12-02 11:45:12 UTC  CROP  P29 P29_c01.jpg scan_box=1260,2014,1368,2073 size=700x382
2026-12-02 11:45:12 UTC  CROP  P31 P31_c01.jpg scan_box=751,2113,895,2181 size=700x331
2026-12-02 11:47:10 UTC  READINGS  places=8 letters=16 seen_sha256=e34e5275318cc1a5b425ae70e52c18e7f3e3a29e542398e4bd2ffe1a78bf2f95
2026-12-02 11:48:51 UTC  CROP  P03 P03_c01.jpg scan_box=825,404,1313,472 size=700x98 on=G02
2026-12-02 11:48:51 UTC  CROP  P16 P16_c01.jpg scan_box=966,1197,1341,1305 size=700x202 on=G03
2026-12-02 11:50:08 UTC  APPLY  places=8 changed=5 page_sha256=f2815452d389297e41f5d3829c8cfd0a2b3a770238b5c1b6cb94a5d1a3924e38 answers_sha256=90f189c5b9a3e0a5b3912595f688c2d086fc33f1e5839455da51bc0ae8f2fffd unknown_commands=0
2026-12-02 11:50:08 UTC  DONE  all conditions hold
2026-12-02 12:13:13 UTC  DONE  all conditions hold
```
