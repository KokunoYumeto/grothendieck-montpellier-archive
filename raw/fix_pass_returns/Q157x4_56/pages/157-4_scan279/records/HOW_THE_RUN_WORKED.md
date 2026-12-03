# How the run worked: Q157x4_56_157-4_279

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_56_157-4_279

Page: cote 157-4, scan 279. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:15 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=24
2026-12-03 16:00:17 UTC  CROP  P03 P03_c01.jpg scan_box=1076,118,1452,215 size=700x181
2026-12-03 16:00:17 UTC  CROP  P05 P05_c01.jpg scan_box=454,289,734,366 size=700x192
2026-12-03 16:00:17 UTC  CROP  P08 P08_c01.jpg scan_box=471,611,705,701 size=700x269
2026-12-03 16:00:18 UTC  CROP  P11 P11_c01.jpg scan_box=254,877,563,979 size=700x231
2026-12-03 16:00:18 UTC  CROP  P13 P13_c01.jpg scan_box=710,1114,964,1203 size=700x245 on=G03
2026-12-03 16:00:18 UTC  CROP  P15 P15_c01.jpg scan_box=871,1272,1173,1379 size=700x248 on=G03
2026-12-03 16:00:18 UTC  CROP  P17 P17_c01.jpg scan_box=1275,1422,1481,1528 size=700x360
2026-12-03 16:00:18 UTC  CROP  P18 P18_c01.jpg scan_box=1202,1558,1489,1686 size=700x312
2026-12-03 16:00:19 UTC  CROP  P19 P19_c01.jpg scan_box=617,1978,876,2093 size=700x311
2026-12-03 16:00:19 UTC  CROP  P24 P24_c01.jpg scan_box=627,2264,1022,2343 size=700x140
2026-12-03 16:00:19 UTC  CROP  P16 P16_c01.jpg scan_box=574,1517,788,1604 size=700x285 on=G03
2026-12-03 16:01:44 UTC  READINGS  places=10 letters=10 seen_sha256=128075f9495463462ae2d4bac6818d54d11b8b06b26583990ba910ece524102e
2026-12-03 16:04:43 UTC  CROP  P17 P17_c02.jpg scan_box=1303,1479,1413,1551 size=700x458 on=G03
2026-12-03 16:04:43 UTC  CROP  X01 X01_c01.jpg scan_box=612,1520,778,1588 size=700x287 on=G03
2026-12-03 16:06:32 UTC  APPLY  places=10 changed=11 page_sha256=326e60d0c2185d02f691f40258f0a3e053e15f5069c5541d40779e6b01ab62ca answers_sha256=1e41e44162ec494d8d4d23eaa1b4c5922f52b2310966cb71cf41fef7da24860b unknown_commands=0
2026-12-03 16:06:33 UTC  DONE  all conditions hold
```
