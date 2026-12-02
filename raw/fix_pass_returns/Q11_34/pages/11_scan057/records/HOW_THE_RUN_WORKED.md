# How the run worked: Q11_34_11_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_34_11_057

Page: cote 11, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 20:16:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:47:59 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=21
2026-12-02 19:51:35 UTC  CROP  P01 P01_c01.jpg scan_box=732,45,994,126 size=700x216
2026-12-02 19:51:36 UTC  CROP  P02 P02_c01.jpg scan_box=1356,299,1612,376 size=700x211
2026-12-02 19:51:36 UTC  CROP  P02 P02_c02.jpg scan_box=774,372,1050,458 size=700x218
2026-12-02 19:51:37 UTC  CROP  P06 P06_c01.jpg scan_box=672,594,891,660 size=700x211
2026-12-02 19:51:37 UTC  CROP  P07 P07_c01.jpg scan_box=920,526,1377,626 size=700x153
2026-12-02 19:51:37 UTC  CROP  P08 P08_c01.jpg scan_box=1273,647,1517,820 size=700x496 on=G02
2026-12-02 19:51:38 UTC  CROP  P11 P11_c01.jpg scan_box=29,1046,279,1135 size=700x249
2026-12-02 19:51:38 UTC  CROP  P13 P13_c01.jpg scan_box=96,1319,529,1536 size=700x351 on=G04
2026-12-02 19:51:39 UTC  CROP  P14 P14_c01.jpg scan_box=136,1560,464,1784 size=700x478 on=G04
2026-12-02 19:51:39 UTC  CROP  P14 P14_c02.jpg scan_box=388,1605,704,1780 size=700x388 on=G04
2026-12-02 19:51:40 UTC  CROP  P15 P15_c01.jpg scan_box=1481,985,1603,1050 size=700x373
2026-12-02 19:51:40 UTC  CROP  P16 P16_c01.jpg scan_box=1174,1120,1412,1197 size=700x226
2026-12-02 19:51:41 UTC  CROP  P17 P17_c01.jpg scan_box=1286,1247,1716,1366 size=700x194
2026-12-02 19:51:41 UTC  CROP  P18 P18_c01.jpg scan_box=993,1263,1234,1403 size=700x407
2026-12-02 19:51:42 UTC  CROP  P18 P18_c02.jpg scan_box=992,1396,1243,1539 size=700x399
2026-12-02 19:51:42 UTC  CROP  P19 P19_c01.jpg scan_box=1269,1318,1709,1611 size=700x466
2026-12-02 19:51:43 UTC  CROP  P20 P20_c01.jpg scan_box=1136,1700,1459,1810 size=700x238
2026-12-02 19:51:43 UTC  CROP  P21 P21_c01.jpg scan_box=486,1884,631,1970 size=700x415
2026-12-02 19:51:44 UTC  CROP  P22 P22_c01.jpg scan_box=15,467,191,627 size=700x636 on=G02
2026-12-02 19:51:44 UTC  CROP  P23 P23_c01.jpg scan_box=29,651,216,789 size=700x517 on=G02
2026-12-02 19:51:44 UTC  CROP  P24 P24_c01.jpg scan_box=1363,705,1454,827 size=522x700 on=G02
2026-12-02 19:55:23 UTC  READINGS  places=18 letters=34 seen_sha256=89833b10e26688ad7734ce7ec6ed436a9b8fe2c881db3e77cfeca07fa95ce301
2026-12-02 19:58:42 UTC  CROP  P24 P24_c02.jpg scan_box=104,1561,170,1612 size=700x541 on=G04
2026-12-02 19:58:43 UTC  CROP  P17 P17_c02.jpg scan_box=1628,1308,1713,1369 size=700x502 on=G03
2026-12-02 20:01:04 UTC  CROP  X01 X01_c01.jpg scan_box=1165,1093,1612,1150 size=700x89 on=G03
2026-12-02 20:01:04 UTC  CROP  X02 X02_c01.jpg scan_box=949,1564,1286,1622 size=700x120 on=G03
2026-12-02 20:07:23 UTC  APPLY-STOPPED  rows P08 and P23 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 20:08:37 UTC  APPLY  places=18 changed=12 page_sha256=c660ec0696effdb3df66f135201c5e0e655b3bd6eb08732ef0674f4637c9479f answers_sha256=da67788bae360ac2f21430d800d28f64521e98bb979e5f28b96c0c23ff883ac5 unknown_commands=0
2026-12-02 20:08:38 UTC  DONE  all conditions hold
2026-12-02 20:16:31 UTC  DONE  all conditions hold
```
