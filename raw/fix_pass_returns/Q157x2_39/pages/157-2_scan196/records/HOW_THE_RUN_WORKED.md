# How the run worked: Q157x2_39_157-2_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_39_157-2_196

Page: cote 157-2, scan 196. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:44:14 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=21
2026-12-03 20:44:25 UTC  CROP  P01 P01_c01.jpg scan_box=522,151,901,271 size=700x222
2026-12-03 20:44:25 UTC  CROP  P01 P01_c02.jpg scan_box=890,146,1130,244 size=700x286
2026-12-03 20:44:25 UTC  CROP  P03 P03_c01.jpg scan_box=276,355,488,441 size=700x284
2026-12-03 20:44:25 UTC  CROP  P05 P05_c01.jpg scan_box=621,421,912,549 size=700x308
2026-12-03 20:44:25 UTC  CROP  P05 P05_c02.jpg scan_box=889,381,1335,510 size=700x202
2026-12-03 20:44:25 UTC  CROP  P11 P11_c01.jpg scan_box=426,1358,1321,1579 size=700x173
2026-12-03 20:44:25 UTC  CROP  P11 P11_c02.jpg scan_box=426,1595,1249,1828 size=700x198
2026-12-03 20:44:25 UTC  CROP  P14 P14_c01.jpg scan_box=1102,1872,1398,1994 size=700x289
2026-12-03 20:44:25 UTC  CROP  P16 P16_c01.jpg scan_box=1425,2055,1583,2155 size=700x443
2026-12-03 20:44:26 UTC  CROP  P20 P20_c01.jpg scan_box=642,2268,868,2341 size=700x226
2026-12-03 20:44:26 UTC  CROP  P21 P21_c01.jpg scan_box=1254,2214,1527,2341 size=700x326
2026-12-03 20:44:47 UTC  READINGS  places=8 letters=8 seen_sha256=18d1ad8d7fcf3efc1f0d636bdffad19ed965f15bbba9df3b915f19c31f2dbf47
2026-12-03 20:44:53 UTC  CROP  X01 X01_c01.jpg scan_box=722,825,1008,961 size=700x333 on=G03
2026-12-03 20:45:41 UTC  APPLY  places=8 changed=3 page_sha256=7d5e89c91bbab7ae355ecb768d9ce65547e05d67426c366b9066148c3368bbf7 answers_sha256=c90f1547845e387c870f4ff0cc9ada2b595bdc16c37640ab439cf5865a39345c unknown_commands=0
2026-12-03 20:45:42 UTC  DONE  all conditions hold
2026-12-03 20:47:39 UTC  DONE  all conditions hold
```
