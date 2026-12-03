# How the run worked: Q157x2_37_157-2_185

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_37_157-2_185

Page: cote 157-2, scan 185. Written by tools/done.py from out/progress.log, 2026-12-03 19:06:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:43:14 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=20
2026-12-03 18:44:16 UTC  CROP  P01 P01_c01.jpg scan_box=585,194,804,273 size=700x253
2026-12-03 18:44:16 UTC  CROP  P03 P03_c01.jpg scan_box=1423,103,1683,235 size=700x355
2026-12-03 18:44:17 UTC  CROP  P03 P03_c02.jpg scan_box=101,236,448,335 size=700x200
2026-12-03 18:44:17 UTC  CROP  P04 P04_c01.jpg scan_box=1000,252,1187,332 size=700x299
2026-12-03 18:44:17 UTC  CROP  P06 P06_c01.jpg scan_box=408,368,561,478 size=700x503
2026-12-03 18:44:17 UTC  CROP  P07 P07_c01.jpg scan_box=558,568,696,646 size=700x396
2026-12-03 18:44:17 UTC  CROP  P08 P08_c01.jpg scan_box=687,859,965,973 size=700x287
2026-12-03 18:44:18 UTC  CROP  P09 P09_c01.jpg scan_box=319,1216,519,1301 size=700x298
2026-12-03 18:44:18 UTC  CROP  P11 P11_c01.jpg scan_box=1142,1536,1404,1658 size=700x326
2026-12-03 18:44:18 UTC  CROP  P14 P14_c01.jpg scan_box=829,1610,1131,1740 size=700x301
2026-12-03 18:44:18 UTC  CROP  P20 P20_c01.jpg scan_box=912,2230,1118,2300 size=700x238
2026-12-03 18:44:18 UTC  CROP  P21 P21_c01.jpg scan_box=10,1405,347,1976 size=413x700 on=G02
2026-12-03 18:44:19 UTC  CROP  P21 P21_c02.jpg scan_box=222,1243,591,1737 size=523x700 on=G02
2026-12-03 18:46:06 UTC  CROP  P21 P21_c03.jpg scan_box=15,1269,587,1964 size=576x700 on=G02
2026-12-03 18:47:53 UTC  READINGS  places=11 letters=11 seen_sha256=439bc017a8e0f0f333ecc886b33bca83067bfb0c1681fe0d7bcf87e7371e9ee8
2026-12-03 18:52:27 UTC  APPLY  places=11 changed=8 page_sha256=ea79a052c0d4b0062454448deb11bc37c4100f5124ce803b648a47f96625f508 answers_sha256=a0f39de6903cbd60fb5b62f2620a7e24366e63b3331611df9b5de2e0ccb291ad unknown_commands=0
2026-12-03 18:52:27 UTC  DONE  all conditions hold
2026-12-03 19:06:19 UTC  DONE  all conditions hold
```
