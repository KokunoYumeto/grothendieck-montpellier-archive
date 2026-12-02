# How the run worked: P79_25_79_244

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_25_79_244

Page: cote 79, scan 244. Written by tools/done.py from out/progress.log, 2026-12-02 08:07:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:23 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=10
2026-12-02 08:03:21 UTC  CROP  P01 P01_c01.jpg scan_box=490,319,1097,412 size=700x107
2026-12-02 08:03:21 UTC  CROP  P01 P01_c02.jpg scan_box=540,404,1063,539 size=700x181
2026-12-02 08:03:21 UTC  CROP  P02 P02_c01.jpg scan_box=260,954,587,1054 size=700x214
2026-12-02 08:03:21 UTC  CROP  P02 P02_c02.jpg scan_box=607,951,778,1041 size=700x368
2026-12-02 08:03:21 UTC  CROP  P03 P03_c01.jpg scan_box=1175,1101,1305,1193 size=700x495
2026-12-02 08:03:21 UTC  CROP  P04 P04_c01.jpg scan_box=1466,1091,1594,1192 size=700x552
2026-12-02 08:03:21 UTC  CROP  P05 P05_c01.jpg scan_box=240,1374,444,1470 size=700x329
2026-12-02 08:03:22 UTC  CROP  P08 P08_c01.jpg scan_box=523,1713,775,1842 size=700x358
2026-12-02 08:03:22 UTC  CROP  P08 P08_c02.jpg scan_box=536,1825,772,1930 size=700x311
2026-12-02 08:03:22 UTC  CROP  P08 P08_c03.jpg scan_box=568,1898,1045,2009 size=700x163
2026-12-02 08:03:22 UTC  CROP  P09 P09_c01.jpg scan_box=776,1983,1107,2084 size=700x214
2026-12-02 08:03:22 UTC  CROP  P10 P10_c01.jpg scan_box=588,2134,1110,2236 size=700x137
2026-12-02 08:03:22 UTC  CROP  P10 P10_c02.jpg scan_box=591,2217,956,2341 size=700x238
2026-12-02 08:04:16 UTC  READINGS  places=8 letters=14 seen_sha256=607ac4513578f0a1496a8658e03032cb5f97228a3ed09f870e51356a04c5ca3a
2026-12-02 08:07:53 UTC  APPLY  places=8 changed=4 page_sha256=85a0a28f0e8ffcbf6fdb900bfb1f92aa0e8272f32de77cf0247ce50c21411ce1 answers_sha256=21c0cf8f3ce9a492e10ec8a928be4a231795b959145c952001ccfa5240bb38a1 unknown_commands=0
2026-12-02 08:07:53 UTC  DONE  all conditions hold
```
