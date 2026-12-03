# How the run worked: Q57_06_57_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_06_57_049

Page: cote 57, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 14:13:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:07:01 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=32
2026-12-03 14:08:31 UTC  CROP  P01 P01_c01.jpg scan_box=952,71,1049,150 size=700x570
2026-12-03 14:08:31 UTC  CROP  P11 P11_c01.jpg scan_box=420,935,534,1028 size=700x571
2026-12-03 14:08:32 UTC  CROP  P13 P13_c01.jpg scan_box=617,937,797,1032 size=700x369
2026-12-03 14:08:32 UTC  CROP  P15 P15_c01.jpg scan_box=446,1083,645,1158 size=700x264
2026-12-03 14:08:32 UTC  CROP  P17 P17_c01.jpg scan_box=577,1163,684,1249 size=700x563
2026-12-03 14:08:32 UTC  CROP  P17 P17_c02.jpg scan_box=781,1169,936,1247 size=700x352
2026-12-03 14:08:32 UTC  CROP  P18 P18_c01.jpg scan_box=1009,1179,1073,1235 size=700x612
2026-12-03 14:08:32 UTC  CROP  P19 P19_c01.jpg scan_box=1198,1178,1522,1262 size=700x181
2026-12-03 14:08:33 UTC  CROP  P20 P20_c01.jpg scan_box=900,1304,1019,1372 size=700x400
2026-12-03 14:08:33 UTC  CROP  P21 P21_c01.jpg scan_box=1404,1318,1602,1387 size=700x244
2026-12-03 14:08:33 UTC  CROP  P23 P23_c01.jpg scan_box=899,1401,990,1474 size=700x562
2026-12-03 14:08:33 UTC  CROP  P26 P26_c01.jpg scan_box=1521,1608,1638,1695 size=700x521
2026-12-03 14:08:33 UTC  CROP  P27 P27_c01.jpg scan_box=410,1705,981,1815 size=700x135
2026-12-03 14:08:33 UTC  CROP  P30 P30_c01.jpg scan_box=1075,1908,1182,1973 size=700x425
2026-12-03 14:08:34 UTC  CROP  P31 P31_c01.jpg scan_box=400,1985,679,2070 size=700x213
2026-12-03 14:08:34 UTC  CROP  P32 P32_c01.jpg scan_box=783,1969,866,2058 size=653x700
2026-12-03 14:10:11 UTC  READINGS  places=16 letters=32 seen_sha256=6ba8118105009cc7ce492db25620c00d7fefd01a5d61c7e0b111d1134529d32f
2026-12-03 14:12:24 UTC  CROP  P07 P07_c01.jpg scan_box=1051,527,1177,612 size=700x472
2026-12-03 14:12:24 UTC  CROP  P10 P10_c01.jpg scan_box=1265,731,1387,815 size=700x482
2026-12-03 14:12:24 UTC  CROP  P34 P34_c01.jpg scan_box=72,1454,282,1626 size=700x573 on=page.jpg
2026-12-03 14:13:41 UTC  APPLY  places=16 changed=4 page_sha256=7aec4af5f0675a8091e60ee1cd14ac658dbf6a69439cb72204ff8d9438980ce2 answers_sha256=4951d72da9aa2a10dbb38cb4005052d8d4519f72a018ded8774710e707876962 unknown_commands=0
2026-12-03 14:13:41 UTC  DONE  all conditions hold
```
