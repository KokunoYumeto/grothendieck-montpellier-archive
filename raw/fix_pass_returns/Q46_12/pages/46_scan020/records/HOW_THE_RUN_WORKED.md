# How the run worked: Q46_12_46_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_12_46_020

Page: cote 46, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:55:51 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=21
2026-12-03 16:56:49 UTC  CROP  P01 P01_c01.jpg scan_box=571,122,738,229 size=700x449
2026-12-03 16:56:49 UTC  CROP  P02 P02_c01.jpg scan_box=1061,111,1494,215 size=700x168
2026-12-03 16:56:49 UTC  CROP  P03 P03_c01.jpg scan_box=1514,124,1650,214 size=700x463
2026-12-03 16:56:50 UTC  CROP  P05 P05_c01.jpg scan_box=632,419,850,506 size=700x279
2026-12-03 16:56:50 UTC  CROP  P05 P05_c02.jpg scan_box=980,453,1164,534 size=700x308
2026-12-03 16:56:50 UTC  CROP  P06 P06_c01.jpg scan_box=1256,542,1376,623 size=700x472
2026-12-03 16:56:50 UTC  CROP  P08 P08_c01.jpg scan_box=614,632,837,719 size=700x273
2026-12-03 16:56:51 UTC  CROP  P08 P08_c02.jpg scan_box=1256,649,1491,732 size=700x247
2026-12-03 16:56:51 UTC  CROP  P09 P09_c01.jpg scan_box=348,826,593,903 size=700x220
2026-12-03 16:56:51 UTC  CROP  P10 P10_c01.jpg scan_box=1362,824,1519,898 size=700x330
2026-12-03 16:56:51 UTC  CROP  P12 P12_c01.jpg scan_box=943,999,1159,1086 size=700x282
2026-12-03 16:56:52 UTC  CROP  P13 P13_c01.jpg scan_box=802,1214,983,1318 size=700x402
2026-12-03 16:56:52 UTC  CROP  P16 P16_c01.jpg scan_box=885,1657,1020,1749 size=700x477
2026-12-03 16:56:52 UTC  CROP  P19 P19_c01.jpg scan_box=871,1937,1190,2019 size=700x180
2026-12-03 16:57:43 UTC  READINGS  places=12 letters=24 seen_sha256=6b70e0bef52e6469f116b81f0feb3bda7cf612c4cfaac8b487273c3c7075cacd
2026-12-03 16:58:25 UTC  CROP  P05 P05_c03.jpg scan_box=1164,459,1277,515 size=700x347
2026-12-03 16:59:41 UTC  APPLY  places=12 changed=3 page_sha256=fdf141709fe2922e84e750f0cfd9a6ab79a8d9bca4ae668946f2f8904f74ebbd answers_sha256=d7e7bd1fefec508b37d0e3e2afb686408955ab5ef6f331f97f8681165132cf0b unknown_commands=0
2026-12-03 16:59:41 UTC  DONE  all conditions hold
2026-12-03 17:18:04 UTC  DONE  all conditions hold
```
