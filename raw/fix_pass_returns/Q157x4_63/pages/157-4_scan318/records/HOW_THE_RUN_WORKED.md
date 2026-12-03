# How the run worked: Q157x4_63_157-4_318

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_63_157-4_318

Page: cote 157-4, scan 318. Written by tools/done.py from out/progress.log, 2026-12-03 16:13:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:04:53 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=24
2026-12-03 16:06:06 UTC  CROP  P01 P01_c01.jpg scan_box=234,97,440,173 size=700x258
2026-12-03 16:06:07 UTC  CROP  P02 P02_c01.jpg scan_box=867,58,1163,150 size=700x218
2026-12-03 16:06:07 UTC  CROP  P03 P03_c01.jpg scan_box=862,152,1118,239 size=700x238
2026-12-03 16:06:07 UTC  CROP  P06 P06_c01.jpg scan_box=1083,522,1567,615 size=700x135
2026-12-03 16:06:07 UTC  CROP  P07 P07_c01.jpg scan_box=1062,593,1265,685 size=700x317
2026-12-03 16:06:08 UTC  CROP  P07 P07_c02.jpg scan_box=1287,588,1643,682 size=700x185
2026-12-03 16:06:08 UTC  CROP  P08 P08_c01.jpg scan_box=643,752,741,815 size=700x450
2026-12-03 16:06:08 UTC  CROP  P11 P11_c01.jpg scan_box=440,923,931,1082 size=700x227
2026-12-03 16:06:09 UTC  CROP  P16 P16_c01.jpg scan_box=675,1477,859,1574 size=700x369
2026-12-03 16:06:09 UTC  CROP  P18 P18_c01.jpg scan_box=426,1614,758,1730 size=700x245
2026-12-03 16:06:09 UTC  CROP  P21 P21_c01.jpg scan_box=803,2016,1017,2182 size=700x543
2026-12-03 16:06:09 UTC  CROP  P23 P23_c01.jpg scan_box=775,2159,885,2241 size=700x522
2026-12-03 16:08:12 UTC  READINGS  places=11 letters=11 seen_sha256=40913260f7d80623239eccdb9aa1b776823d0b6838dc3a5a448d60b5d3760968
2026-12-03 16:10:26 UTC  CROP  X01 X01_c01.jpg scan_box=1006,1546,1359,1662 size=700x230 on=G03
2026-12-03 16:10:26 UTC  CROP  X02 X02_c01.jpg scan_box=782,1896,990,2001 size=700x353 on=G04
2026-12-03 16:13:09 UTC  APPLY  places=11 changed=12 page_sha256=ddc41f1e1ed67f8092d766492718a5c57bd193748b0a7c898157f16f8518ffee answers_sha256=a45f926febb683d160727c6a8a290530dd1c6443ac1299751d55deef953b8192 unknown_commands=0
2026-12-03 16:13:10 UTC  DONE  all conditions hold
2026-12-03 16:13:27 UTC  DONE  all conditions hold
```
