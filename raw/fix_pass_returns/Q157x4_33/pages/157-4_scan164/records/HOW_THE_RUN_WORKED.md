# How the run worked: Q157x4_33_157-4_164

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_33_157-4_164

Page: cote 157-4, scan 164. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:09 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-03 15:30:12 UTC  CROP  P01 P01_c01.jpg scan_box=662,24,754,92 size=700x517
2026-12-03 15:30:13 UTC  CROP  P02 P02_c01.jpg scan_box=1498,155,1663,233 size=700x331
2026-12-03 15:30:13 UTC  CROP  P03 P03_c01.jpg scan_box=656,252,795,322 size=700x353
2026-12-03 15:30:14 UTC  CROP  P06 P06_c01.jpg scan_box=1345,419,1448,499 size=700x544
2026-12-03 15:30:14 UTC  CROP  P07 P07_c01.jpg scan_box=775,589,940,663 size=700x314
2026-12-03 15:30:14 UTC  CROP  P08 P08_c01.jpg scan_box=1336,792,1660,889 size=700x210
2026-12-03 15:30:14 UTC  CROP  P09 P09_c01.jpg scan_box=857,1174,1196,1275 size=700x209
2026-12-03 15:30:15 UTC  CROP  P11 P11_c01.jpg scan_box=524,1349,822,1451 size=700x240
2026-12-03 15:30:15 UTC  CROP  P12 P12_c01.jpg scan_box=292,1559,513,1646 size=700x276
2026-12-03 15:30:15 UTC  CROP  P12 P12_c02.jpg scan_box=851,1503,1146,1596 size=700x221
2026-12-03 15:30:16 UTC  CROP  P15 P15_c01.jpg scan_box=1131,1952,1255,2025 size=700x412
2026-12-03 15:30:16 UTC  CROP  P16 P16_c01.jpg scan_box=1068,2080,1161,2144 size=700x482
2026-12-03 15:30:50 UTC  CROP  P06 P06_c02.jpg scan_box=1377,447,1492,505 size=700x353
2026-12-03 15:31:14 UTC  READINGS  places=11 letters=11 seen_sha256=b767f303ed2fbc3e8fffaa51c0a0c5dbb727d8541c0c32018ac11fec9c34ebea
2026-12-03 15:31:48 UTC  CROP  P11 P11_c02.jpg scan_box=219,1403,398,1491 size=700x344
2026-12-03 15:33:12 UTC  APPLY  places=11 changed=8 page_sha256=6c1a8f8a792c9b7b4277074243b64043eb4055f81b0f07438df456605147886d answers_sha256=3c72dce431fcaf38851bae70be63f78253e9d2d4e18dba3dfb46c559e438945f unknown_commands=0
2026-12-03 15:33:13 UTC  DONE  all conditions hold
```
