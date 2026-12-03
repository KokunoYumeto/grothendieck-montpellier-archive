# How the run worked: Q157x4_55_157-4_275

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_55_157-4_275

Page: cote 157-4, scan 275. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:47 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=29
2026-12-03 15:36:39 UTC  CROP  P05 P05_c01.jpg scan_box=1084,571,1261,639 size=700x269
2026-12-03 15:36:39 UTC  CROP  P12 P12_c01.jpg scan_box=317,1222,560,1325 size=700x297 on=G02
2026-12-03 15:36:40 UTC  CROP  P13 P13_c01.jpg scan_box=271,1226,823,1402 size=700x223
2026-12-03 15:36:41 UTC  CROP  P13 P13_c02.jpg scan_box=800,1137,1361,1310 size=700x216
2026-12-03 15:36:41 UTC  CROP  P13 P13_c03.jpg scan_box=1336,1098,1665,1239 size=700x300
2026-12-03 15:36:42 UTC  CROP  P14 P14_c01.jpg scan_box=1091,1210,1503,1299 size=700x151
2026-12-03 15:36:43 UTC  CROP  P17 P17_c01.jpg scan_box=1375,1255,1665,1383 size=700x309
2026-12-03 15:36:43 UTC  CROP  P19 P19_c01.jpg scan_box=533,1561,834,1679 size=700x274 on=G03
2026-12-03 15:36:44 UTC  CROP  P20 P20_c01.jpg scan_box=1002,1532,1161,1616 size=700x370 on=G03
2026-12-03 15:36:44 UTC  CROP  P21 P21_c01.jpg scan_box=599,1696,916,1822 size=700x278
2026-12-03 15:36:45 UTC  CROP  P23 P23_c01.jpg scan_box=520,1905,635,1990 size=700x517
2026-12-03 15:36:45 UTC  CROP  P26 P26_c01.jpg scan_box=658,2017,856,2108 size=700x322
2026-12-03 15:36:46 UTC  CROP  P29 P29_c01.jpg scan_box=616,2151,863,2241 size=700x255
2026-12-03 15:39:25 UTC  READINGS  places=11 letters=11 seen_sha256=e4e5746a3735bafb96a7a73136d63eb0baf53e6df3178bff966f7da3da74e94c
2026-12-03 15:40:33 UTC  CROP  P13 P13_c04.jpg scan_box=610,1208,764,1313 size=700x477
2026-12-03 15:40:34 UTC  CROP  P17 P17_c02.jpg scan_box=87,1390,602,1566 size=700x239 on=page.jpg
2026-12-03 15:44:49 UTC  APPLY  places=11 changed=11 page_sha256=ff9ebe90780996d29d9c2db39360a7e060637bfaf86ae6897581b43f62024ea0 answers_sha256=bc26ca5fffb0b7f44b7041b5f14ede3842825408400fdf7ea82a0da1f516a445 unknown_commands=0
2026-12-03 15:44:49 UTC  DONE  all conditions hold
```
