# How the run worked: Q29_23_29_157

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_23_29_157

Page: cote 29, scan 157. Written by tools/done.py from out/progress.log, 2026-12-03 08:55:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 10 |
| SENSE | 1 |
| SKELETON | 13 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 23 |
| low | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 23 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:50:18 UTC  PLACES  places=33 pictures=5 his=4 placed_by_map=32
2026-12-03 08:51:21 UTC  CROP  P01 P01_c01.jpg scan_box=569,77,832,182 size=700x279
2026-12-03 08:51:22 UTC  CROP  P02 P02_c01.jpg scan_box=1334,75,1756,222 size=700x244
2026-12-03 08:51:22 UTC  CROP  P04 P04_c01.jpg scan_box=702,167,959,273 size=700x289
2026-12-03 08:51:22 UTC  CROP  P05 P05_c01.jpg scan_box=1284,204,1592,298 size=700x214
2026-12-03 08:51:22 UTC  CROP  P06 P06_c01.jpg scan_box=289,255,587,393 size=700x324
2026-12-03 08:51:22 UTC  CROP  P07 P07_c01.jpg scan_box=1317,299,1431,384 size=700x522
2026-12-03 08:51:22 UTC  CROP  P08 P08_c01.jpg scan_box=193,371,565,500 size=700x243
2026-12-03 08:51:23 UTC  CROP  P10 P10_c01.jpg scan_box=446,488,754,574 size=700x195
2026-12-03 08:51:23 UTC  CROP  P12 P12_c01.jpg scan_box=478,569,809,662 size=700x197
2026-12-03 08:51:23 UTC  CROP  P13 P13_c01.jpg scan_box=1051,556,1244,648 size=700x334
2026-12-03 08:51:23 UTC  CROP  P14 P14_c01.jpg scan_box=789,711,1095,807 size=700x220
2026-12-03 08:51:23 UTC  CROP  P15 P15_c01.jpg scan_box=1179,785,1724,880 size=700x122
2026-12-03 08:51:23 UTC  CROP  P16 P16_c01.jpg scan_box=1174,883,1283,963 size=700x514
2026-12-03 08:51:24 UTC  CROP  P17 P17_c01.jpg scan_box=1327,881,1423,952 size=700x518
2026-12-03 08:51:24 UTC  CROP  P18 P18_c01.jpg scan_box=1478,880,1622,959 size=700x384
2026-12-03 08:51:24 UTC  CROP  P19 P19_c01.jpg scan_box=1618,868,1764,947 size=700x379
2026-12-03 08:51:24 UTC  CROP  P21 P21_c01.jpg scan_box=872,1130,1023,1226 size=700x445
2026-12-03 08:51:24 UTC  CROP  P24 P24_c01.jpg scan_box=707,1237,794,1311 size=700x595
2026-12-03 08:51:24 UTC  CROP  P25 P25_c01.jpg scan_box=539,1334,767,1413 size=700x243
2026-12-03 08:51:25 UTC  CROP  P26 P26_c01.jpg scan_box=1460,1438,1655,1532 size=700x337
2026-12-03 08:51:25 UTC  CROP  P27 P27_c01.jpg scan_box=413,1566,1118,1652 size=700x85
2026-12-03 08:51:25 UTC  CROP  P28 P28_c01.jpg scan_box=1019,1689,1609,1795 size=700x126
2026-12-03 08:51:25 UTC  CROP  P29 P29_c01.jpg scan_box=637,1816,779,1912 size=700x473
2026-12-03 08:51:25 UTC  CROP  P30 P30_c01.jpg scan_box=822,1812,1092,1909 size=700x251
2026-12-03 08:51:26 UTC  CROP  P31 P31_c01.jpg scan_box=723,1910,1074,2023 size=700x225
2026-12-03 08:51:26 UTC  CROP  P32 P32_c01.jpg scan_box=1141,1906,1300,1988 size=700x361
2026-12-03 08:51:26 UTC  CROP  P33 P33_c01.jpg scan_box=167,374,435,515 size=700x368 on=page.jpg
2026-12-03 08:52:30 UTC  READINGS  places=33 letters=65 seen_sha256=6299e0fed531fb5a7ed7d2fb54654190398a2551fcd5a97acb4df72fb93501f2
2026-12-03 08:54:06 UTC  CROP  P27 P27_c02.jpg scan_box=841,1537,1557,1624 size=700x85
2026-12-03 08:54:06 UTC  CROP  P31 P31_c02.jpg scan_box=987,1927,1058,1991 size=700x631
2026-12-03 08:54:07 UTC  CROP  P33 P33_c02.jpg scan_box=143,367,522,511 size=700x266 on=page.jpg
2026-12-03 08:55:53 UTC  APPLY  places=33 changed=4 page_sha256=094823dc8791ab709b5af5696fdc0b619b06af3530a453bfad835da700d5926d answers_sha256=3e48c62b4a7a8a831c01db19d8e3c0ce4486d24f79c434ece64a65eb8d072bcb unknown_commands=0
2026-12-03 08:55:53 UTC  DONE  all conditions hold
```
