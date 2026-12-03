# How the run worked: Q157x4_12_157-4_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_12_157-4_057

Page: cote 157-4, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:25 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=15
2026-12-03 15:38:52 UTC  CROP  P03 P03_c01.jpg scan_box=566,260,746,367 size=700x416
2026-12-03 15:38:52 UTC  CROP  P04 P04_c01.jpg scan_box=789,265,1043,358 size=700x256
2026-12-03 15:38:52 UTC  CROP  P10 P10_c01.jpg scan_box=215,871,335,938 size=700x391
2026-12-03 15:38:52 UTC  CROP  P11 P11_c01.jpg scan_box=644,806,949,913 size=700x246
2026-12-03 15:38:53 UTC  CROP  P14 P14_c01.jpg scan_box=1031,1459,1183,1569 size=700x507
2026-12-03 15:38:53 UTC  CROP  P16 P16_c01.jpg scan_box=1108,1032,1605,1122 size=700x127 on=G03
2026-12-03 15:38:53 UTC  CROP  P17 P17_c01.jpg scan_box=824,1111,1008,1177 size=700x251 on=G03
2026-12-03 15:38:54 UTC  CROP  P18 P18_c01.jpg scan_box=202,1137,366,1283 size=700x623
2026-12-03 15:38:54 UTC  CROP  P19 P19_c01.jpg scan_box=44,752,239,1160 size=335x700 on=G03
2026-12-03 15:40:35 UTC  READINGS  places=9 letters=9 seen_sha256=792fa156be319510966b4443a62527e04f9736b9fa7ccd30be393ef5c56b1f78
2026-12-03 15:42:47 UTC  CROP  P18 P18_c02.jpg scan_box=648,946,932,1077 size=700x323 on=G03
2026-12-03 15:42:47 UTC  CROP  P19 P19_c02.jpg scan_box=1261,1153,1424,1236 size=700x356 on=G03
2026-12-03 15:42:48 UTC  CROP  X01 X01_c01.jpg scan_box=697,957,826,1024 size=700x364 on=G03
2026-12-03 15:45:57 UTC  APPLY  places=9 changed=8 page_sha256=0476377a6069ad762f8ad96a3355b439917fdc9dfd0ac4ab4a66cd1cb153ca96 answers_sha256=3b146518684cbce7e91d12617ade384f1c38860a98d1d3502431c36bedaa0711 unknown_commands=0
2026-12-03 15:45:58 UTC  DONE  all conditions hold
```
