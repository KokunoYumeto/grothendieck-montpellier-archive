# How the run worked: Q156x8_23_156-8_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_23_156-8_117

Page: cote 156-8, scan 117. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:17:47 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=23
2026-12-03 14:20:08 UTC  CROP  P03 P03_c01.jpg scan_box=647,284,974,414 size=700x278
2026-12-03 14:20:08 UTC  CROP  P04 P04_c01.jpg scan_box=304,405,876,504 size=700x121
2026-12-03 14:20:08 UTC  CROP  P05 P05_c01.jpg scan_box=1328,533,1663,685 size=700x318
2026-12-03 14:20:08 UTC  CROP  P06 P06_c01.jpg scan_box=244,651,756,777 size=700x172
2026-12-03 14:20:08 UTC  CROP  P07 P07_c01.jpg scan_box=733,648,894,800 size=700x661
2026-12-03 14:20:08 UTC  CROP  P08 P08_c01.jpg scan_box=759,648,1049,801 size=700x369
2026-12-03 14:20:09 UTC  CROP  P10 P10_c01.jpg scan_box=1238,784,1321,865 size=700x683
2026-12-03 14:20:09 UTC  CROP  P11 P11_c01.jpg scan_box=294,958,411,1036 size=700x467
2026-12-03 14:20:09 UTC  CROP  P12 P12_c01.jpg scan_box=1252,823,1666,947 size=700x210
2026-12-03 14:20:09 UTC  CROP  P14 P14_c01.jpg scan_box=1143,948,1624,1044 size=700x140
2026-12-03 14:20:09 UTC  CROP  P14 P14_c02.jpg scan_box=539,1127,1042,1271 size=700x200
2026-12-03 14:20:09 UTC  CROP  P15 P15_c01.jpg scan_box=707,1186,1071,1369 size=700x352
2026-12-03 14:20:10 UTC  CROP  P15 P15_c02.jpg scan_box=1106,1174,1472,1299 size=700x239
2026-12-03 14:20:10 UTC  CROP  P17 P17_c01.jpg scan_box=532,1482,946,1608 size=700x213
2026-12-03 14:20:10 UTC  CROP  P18 P18_c01.jpg scan_box=733,1691,990,1779 size=700x240
2026-12-03 14:20:10 UTC  CROP  P19 P19_c01.jpg scan_box=305,1797,519,1918 size=700x396
2026-12-03 14:20:10 UTC  CROP  P20 P20_c01.jpg scan_box=317,1941,447,2034 size=700x501
2026-12-03 14:20:10 UTC  CROP  P22 P22_c01.jpg scan_box=326,2103,616,2208 size=700x253
2026-12-03 14:20:11 UTC  CROP  P23 P23_c01.jpg scan_box=940,2062,1286,2156 size=700x190
2026-12-03 14:20:11 UTC  CROP  P24 P24_c01.jpg scan_box=26,309,314,547 size=700x578
2026-12-03 14:22:29 UTC  READINGS  places=18 letters=34 seen_sha256=9c6f868d0819e8c874665049bf04b8b5d611243360cef2b61d21a139b4be808b
2026-12-03 14:25:07 UTC  CROP  P05 P05_c02.jpg scan_box=1117,539,1305,627 size=700x328
2026-12-03 14:27:12 UTC  APPLY  places=18 changed=11 page_sha256=6325d002c4329cc073098e3d9b0e91b137d21319bca0867c5740e3c55d7a3d46 answers_sha256=d0dd8da6ab78124cef5b41215e7c74c7349a97279037eed9fb8005c44b987d7f unknown_commands=0
2026-12-03 14:27:12 UTC  DONE  all conditions hold
2026-12-03 14:49:35 UTC  DONE  all conditions hold
```
