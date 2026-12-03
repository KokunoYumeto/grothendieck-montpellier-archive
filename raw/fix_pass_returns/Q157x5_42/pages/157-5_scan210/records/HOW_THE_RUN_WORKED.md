# How the run worked: Q157x5_42_157-5_210

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_42_157-5_210

Page: cote 157-5, scan 210. Written by tools/done.py from out/progress.log, 2026-12-03 18:13:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:09:12 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=24
2026-12-03 18:10:39 UTC  CROP  P03 P03_c01.jpg scan_box=1418,468,1530,573 size=700x656
2026-12-03 18:10:39 UTC  CROP  P04 P04_c01.jpg scan_box=273,596,740,721 size=700x187
2026-12-03 18:10:39 UTC  CROP  P05 P05_c01.jpg scan_box=1223,562,1488,660 size=700x259
2026-12-03 18:10:40 UTC  CROP  P08 P08_c01.jpg scan_box=557,1194,860,1336 size=700x328 on=G03
2026-12-03 18:10:40 UTC  CROP  P09 P09_c01.jpg scan_box=360,1327,749,1452 size=700x225 on=G03
2026-12-03 18:10:40 UTC  CROP  P14 P14_c01.jpg scan_box=399,1561,743,1733 size=700x350
2026-12-03 18:10:40 UTC  CROP  P16 P16_c01.jpg scan_box=535,1926,887,2056 size=700x259
2026-12-03 18:10:40 UTC  CROP  P19 P19_c01.jpg scan_box=1173,2077,1397,2168 size=700x284
2026-12-03 18:10:41 UTC  CROP  P20 P20_c01.jpg scan_box=375,2267,714,2358 size=700x188
2026-12-03 18:10:41 UTC  CROP  P24 P24_c01.jpg scan_box=1355,2279,1513,2357 size=700x346
2026-12-03 18:11:17 UTC  CROP  P08 P08_c02.jpg scan_box=247,1277,447,1363 size=700x301 on=G03
2026-12-03 18:11:18 UTC  CROP  P24 P24_c02.jpg scan_box=1339,2218,1542,2310 size=700x317
2026-12-03 18:11:49 UTC  READINGS  places=10 letters=10 seen_sha256=fc2ab4ec928439ec1e7b8459ed6331dce2a39bdd3206a8c732bf86ec5ae6af77
2026-12-03 18:13:38 UTC  APPLY  places=10 changed=3 page_sha256=b7be04d2c46afcb335900a7c4bc7c7bc9459251e41c897edbedbf9b9c989b3ff answers_sha256=9027e09f181d2c6bcf1cd1094ea2163e2137737184ca082c2b47c6dc9db9f56c unknown_commands=0
2026-12-03 18:13:39 UTC  DONE  all conditions hold
```
