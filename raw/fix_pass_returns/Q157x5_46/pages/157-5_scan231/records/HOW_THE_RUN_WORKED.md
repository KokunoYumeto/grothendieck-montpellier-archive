# How the run worked: Q157x5_46_157-5_231

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_46_157-5_231

Page: cote 157-5, scan 231. Written by tools/done.py from out/progress.log, 2026-12-03 15:06:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| mine | 16 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 7 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:57:40 UTC  PLACES  places=21 pictures=3 his=0 placed_by_map=28
2026-12-03 14:59:19 UTC  CROP  P01 P01_c01.jpg scan_box=552,187,803,279 size=700x257
2026-12-03 14:59:19 UTC  CROP  P02 P02_c01.jpg scan_box=550,259,696,336 size=700x369
2026-12-03 14:59:20 UTC  CROP  P03 P03_c01.jpg scan_box=773,243,899,321 size=700x433
2026-12-03 14:59:20 UTC  CROP  P04 P04_c01.jpg scan_box=215,367,353,440 size=700x370
2026-12-03 14:59:21 UTC  CROP  P05 P05_c01.jpg scan_box=527,309,987,433 size=700x189
2026-12-03 14:59:21 UTC  CROP  P07 P07_c01.jpg scan_box=1253,437,1404,546 size=700x505
2026-12-03 14:59:22 UTC  CROP  P08 P08_c01.jpg scan_box=563,575,759,705 size=700x464
2026-12-03 14:59:22 UTC  CROP  P09 P09_c01.jpg scan_box=948,563,1061,657 size=700x582
2026-12-03 14:59:23 UTC  CROP  P12 P12_c01.jpg scan_box=282,1174,745,1347 size=700x262 on=G02
2026-12-03 14:59:23 UTC  CROP  P14 P14_c01.jpg scan_box=803,1255,1038,1361 size=700x316 on=G02
2026-12-03 14:59:24 UTC  CROP  P15 P15_c01.jpg scan_box=1254,1200,1399,1305 size=700x507 on=G02
2026-12-03 14:59:24 UTC  CROP  P17 P17_c01.jpg scan_box=1431,1287,1631,1364 size=700x270
2026-12-03 14:59:25 UTC  CROP  P18 P18_c01.jpg scan_box=840,1550,977,1613 size=700x322
2026-12-03 14:59:25 UTC  CROP  P19 P19_c01.jpg scan_box=1439,1444,1637,1536 size=700x325
2026-12-03 14:59:26 UTC  CROP  P21 P21_c01.jpg scan_box=1212,1733,1587,1854 size=700x226
2026-12-03 14:59:26 UTC  CROP  P24 P24_c01.jpg scan_box=660,2099,864,2168 size=700x237 on=G03
2026-12-03 14:59:27 UTC  CROP  P25 P25_c01.jpg scan_box=871,2138,974,2199 size=700x415 on=G03
2026-12-03 14:59:27 UTC  CROP  P26 P26_c01.jpg scan_box=1460,2062,1560,2142 size=700x560 on=G03
2026-12-03 14:59:28 UTC  CROP  P27 P27_c01.jpg scan_box=596,2242,825,2304 size=700x190
2026-12-03 15:01:27 UTC  CROP  P16 P16_c01.jpg scan_box=701,1365,899,1465 size=700x354 on=G02
2026-12-03 15:01:28 UTC  CROP  P20 P20_c01.jpg scan_box=997,1691,1145,1785 size=700x445
2026-12-03 15:01:28 UTC  CROP  X01 X01_c01.jpg scan_box=1386,1025,1512,1119 size=700x522 on=G02
2026-12-03 15:01:59 UTC  READINGS  places=21 letters=21 seen_sha256=817a8408840fc3f424e8614f476b32e75f738b7d2510b466c333613526c9a1a1
2026-12-03 15:04:04 UTC  CROP  X02 X02_c01.jpg scan_box=1144,792,1249,864 size=700x480 on=G01
2026-12-03 15:04:04 UTC  CROP  X03 X03_c01.jpg scan_box=283,1821,380,1896 size=700x541 on=G02
2026-12-03 15:06:00 UTC  APPLY  places=21 changed=22 page_sha256=795fc10345ac55e5257313f411dcec3fc8064aed445f1104a7f3e0f1e2fed0a6 answers_sha256=0714d8b97892e5259c25b3515d9c1a8275808c3f02774b15514ea2d141551c77 unknown_commands=0
2026-12-03 15:06:00 UTC  DONE  all conditions hold
```
