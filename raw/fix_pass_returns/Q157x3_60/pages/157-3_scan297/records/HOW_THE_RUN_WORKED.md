# How the run worked: Q157x3_60_157-3_297

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_60_157-3_297

Page: cote 157-3, scan 297. Written by tools/done.py from out/progress.log, 2026-12-03 17:03:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:57:25 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-03 16:58:49 UTC  CROP  P01 P01_c01.jpg scan_box=825,134,926,200 size=700x457
2026-12-03 16:58:49 UTC  CROP  P02 P02_c01.jpg scan_box=360,239,807,327 size=700x138
2026-12-03 16:58:49 UTC  CROP  P02 P02_c02.jpg scan_box=916,224,1094,315 size=700x358
2026-12-03 16:58:49 UTC  CROP  P03 P03_c01.jpg scan_box=363,333,557,410 size=700x278
2026-12-03 16:58:50 UTC  CROP  P04 P04_c01.jpg scan_box=645,400,870,490 size=700x280
2026-12-03 16:58:50 UTC  CROP  P05 P05_c01.jpg scan_box=908,418,1003,468 size=700x368
2026-12-03 16:58:50 UTC  CROP  P07 P07_c01.jpg scan_box=1143,555,1283,632 size=700x385
2026-12-03 16:58:50 UTC  CROP  P09 P09_c01.jpg scan_box=659,1026,784,1074 size=700x269
2026-12-03 16:58:50 UTC  CROP  P10 P10_c01.jpg scan_box=684,1085,798,1175 size=700x553
2026-12-03 16:58:51 UTC  CROP  P11 P11_c01.jpg scan_box=622,1252,1124,1354 size=700x142
2026-12-03 16:58:51 UTC  CROP  P12 P12_c01.jpg scan_box=970,1312,1227,1422 size=700x300
2026-12-03 16:58:51 UTC  CROP  P12 P12_c02.jpg scan_box=1187,1402,1365,1489 size=700x342
2026-12-03 16:58:51 UTC  CROP  P16 P16_c01.jpg scan_box=229,2141,442,2236 size=700x312
2026-12-03 16:58:51 UTC  CROP  P18 P18_c01.jpg scan_box=666,2196,995,2279 size=700x177
2026-12-03 16:58:51 UTC  CROP  P18 P18_c02.jpg scan_box=669,2272,1013,2343 size=700x144
2026-12-03 16:58:52 UTC  CROP  P19 P19_c01.jpg scan_box=0,574,328,914 size=675x700 on=page.jpg
2026-12-03 16:58:52 UTC  CROP  P19 P19_c02.jpg scan_box=231,323,604,619 size=700x555 on=page.jpg
2026-12-03 16:58:52 UTC  CROP  P19 P19_c03.jpg scan_box=543,23,808,347 size=573x700 on=page.jpg
2026-12-03 16:59:46 UTC  CROP  P04 P04_c02.jpg scan_box=919,461,1615,594 size=700x134 on=G01
2026-12-03 17:00:58 UTC  READINGS  places=13 letters=13 seen_sha256=75318dd3b7287ff3d864ffff8d92e7f616b73c50cb650b9bb19aae116c65956d
2026-12-03 17:03:54 UTC  APPLY  places=13 changed=11 page_sha256=6e2a29cf828ebd19d97c19d74cfb9b5f59cebfbf7b053388b4c4c789b8d0bbde answers_sha256=192851e3975269f9e4fb72f2d32380af3371405876f15fc0db4e04fc64b91095 unknown_commands=0
2026-12-03 17:03:54 UTC  DONE  all conditions hold
```
