# How the run worked: Q57_37_57_275

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_37_57_275

Page: cote 57, scan 275. Written by tools/done.py from out/progress.log, 2026-12-03 14:15:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:09:35 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=30
2026-12-03 14:10:46 UTC  CROP  P02 P02_c01.jpg scan_box=975,291,1184,369 size=700x261
2026-12-03 14:10:47 UTC  CROP  P03 P03_c01.jpg scan_box=219,459,368,536 size=700x362
2026-12-03 14:10:47 UTC  CROP  P06 P06_c01.jpg scan_box=689,688,813,759 size=700x401
2026-12-03 14:10:47 UTC  CROP  P07 P07_c01.jpg scan_box=955,691,1044,759 size=700x535
2026-12-03 14:10:48 UTC  CROP  P08 P08_c01.jpg scan_box=1509,697,1654,774 size=700x372
2026-12-03 14:10:48 UTC  CROP  P09 P09_c01.jpg scan_box=614,770,743,855 size=700x461
2026-12-03 14:10:49 UTC  CROP  P10 P10_c01.jpg scan_box=1361,777,1487,859 size=700x456
2026-12-03 14:10:49 UTC  CROP  P11 P11_c01.jpg scan_box=768,863,1222,931 size=700x105
2026-12-03 14:10:50 UTC  CROP  P13 P13_c01.jpg scan_box=674,922,880,995 size=700x248
2026-12-03 14:10:50 UTC  CROP  P15 P15_c01.jpg scan_box=1551,913,1666,1001 size=700x536
2026-12-03 14:10:50 UTC  CROP  P22 P22_c01.jpg scan_box=304,1242,407,1310 size=700x462
2026-12-03 14:10:51 UTC  CROP  P23 P23_c01.jpg scan_box=832,1244,946,1310 size=700x405
2026-12-03 14:10:51 UTC  CROP  P24 P24_c01.jpg scan_box=603,1341,705,1415 size=700x508
2026-12-03 14:10:52 UTC  CROP  P24 P24_c02.jpg scan_box=847,1339,940,1416 size=700x580
2026-12-03 14:10:52 UTC  CROP  P25 P25_c01.jpg scan_box=549,1455,697,1527 size=700x341
2026-12-03 14:10:52 UTC  CROP  P26 P26_c01.jpg scan_box=287,1544,439,1649 size=700x484
2026-12-03 14:10:53 UTC  CROP  P27 P27_c01.jpg scan_box=1027,1636,1308,1714 size=700x194
2026-12-03 14:10:53 UTC  CROP  P28 P28_c01.jpg scan_box=978,1859,1148,1931 size=700x296
2026-12-03 14:10:53 UTC  CROP  P30 P30_c01.jpg scan_box=1110,1951,1207,2023 size=700x520
2026-12-03 14:12:15 UTC  READINGS  places=21 letters=42 seen_sha256=b410591814549039762fef32e4320d09d9c648ba878a67a989fc484cf62f0234
2026-12-03 14:13:14 UTC  CROP  P08 P08_c02.jpg scan_box=1496,687,1671,794 size=700x428 on=page.jpg
2026-12-03 14:15:44 UTC  APPLY  places=21 changed=9 page_sha256=5082f1d74ec7b4c60f96cd709fc9faadfb4b8f982387251e2f82ade521ecd55a answers_sha256=5cf1e3b7b8935a0ee16fd63bc1bc459fbfbccff21066bc0bb8b7c642a91df423 unknown_commands=0
2026-12-03 14:15:44 UTC  DONE  all conditions hold
```
