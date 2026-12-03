# How the run worked: Q157x4_03_157-4_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_03_157-4_013

Page: cote 157-4, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:00 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=14
2026-12-03 15:29:14 UTC  CROP  P03 P03_c01.jpg scan_box=928,168,1137,267 size=700x332
2026-12-03 15:29:15 UTC  CROP  P04 P04_c01.jpg scan_box=895,334,1009,430 size=700x589
2026-12-03 15:29:16 UTC  CROP  P04 P04_c02.jpg scan_box=931,420,1039,511 size=700x590
2026-12-03 15:29:17 UTC  CROP  P06 P06_c01.jpg scan_box=1079,473,1312,542 size=700x207
2026-12-03 15:29:17 UTC  CROP  P07 P07_c01.jpg scan_box=232,680,517,768 size=700x216
2026-12-03 15:29:18 UTC  CROP  P09 P09_c01.jpg scan_box=320,890,568,1016 size=700x356
2026-12-03 15:29:19 UTC  CROP  P10 P10_c01.jpg scan_box=1003,937,1228,1008 size=700x221
2026-12-03 15:29:19 UTC  CROP  P11 P11_c01.jpg scan_box=1026,1298,1197,1390 size=700x377
2026-12-03 15:29:20 UTC  CROP  P11 P11_c02.jpg scan_box=1291,1372,1606,1462 size=700x200
2026-12-03 15:29:20 UTC  CROP  P12 P12_c01.jpg scan_box=520,2002,583,2074 size=612x700
2026-12-03 15:29:21 UTC  CROP  P13 P13_c01.jpg scan_box=1086,2151,1231,2213 size=700x299
2026-12-03 15:29:21 UTC  CROP  P14 P14_c01.jpg scan_box=253,2261,365,2343 size=700x512
2026-12-03 15:31:49 UTC  READINGS  places=10 letters=10 seen_sha256=bd85621fee15fd1cefa5eb8023ca93ee869edb0000db7a655fc3ec82cd68b92a
2026-12-03 15:33:48 UTC  CROP  P10 P10_c02.jpg scan_box=999,1323,1162,1392 size=700x296 on=G03
2026-12-03 15:33:48 UTC  CROP  X01 X01_c01.jpg scan_box=1237,2210,1347,2301 size=700x579 on=G05
2026-12-03 15:35:26 UTC  APPLY  places=10 changed=8 page_sha256=0cb2fb64abee4326a5d2a9f63c2ef732acf21d642b3f177199cc2729115a6f9b answers_sha256=3f0d71da3dd11e8e5a3db2fa33a428fa6e9b63a7f8228a9f929697537ec6b26b unknown_commands=0
2026-12-03 15:35:26 UTC  DONE  all conditions hold
```
