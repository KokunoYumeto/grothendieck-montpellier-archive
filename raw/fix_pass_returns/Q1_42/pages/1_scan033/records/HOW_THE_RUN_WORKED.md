# How the run worked: Q1_42_1_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_42_1_033

Page: cote 1, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:11 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=26
2026-12-02 08:22:38 UTC  CROP  P01 P01_c01.jpg scan_box=390,57,544,120 size=700x286
2026-12-02 08:22:39 UTC  CROP  P02 P02_c01.jpg scan_box=1056,51,1366,137 size=700x194
2026-12-02 08:22:39 UTC  CROP  P03 P03_c01.jpg scan_box=526,146,669,201 size=700x269
2026-12-02 08:22:39 UTC  CROP  P05 P05_c01.jpg scan_box=736,281,869,363 size=700x432
2026-12-02 08:22:39 UTC  CROP  P05 P05_c02.jpg scan_box=341,374,678,471 size=700x201
2026-12-02 08:22:39 UTC  CROP  P06 P06_c01.jpg scan_box=1468,393,1676,455 size=700x209
2026-12-02 08:22:39 UTC  CROP  P08 P08_c01.jpg scan_box=793,776,1236,845 size=700x109
2026-12-02 08:22:40 UTC  CROP  P11 P11_c01.jpg scan_box=1099,1009,1229,1069 size=700x323
2026-12-02 08:22:40 UTC  CROP  P12 P12_c01.jpg scan_box=800,1106,1237,1189 size=700x133
2026-12-02 08:22:40 UTC  CROP  P14 P14_c01.jpg scan_box=896,1211,1124,1285 size=700x227
2026-12-02 08:22:40 UTC  CROP  P16 P16_c01.jpg scan_box=1027,1357,1173,1400 size=700x206
2026-12-02 08:22:40 UTC  CROP  P17 P17_c01.jpg scan_box=1445,1382,1584,1458 size=700x383
2026-12-02 08:22:40 UTC  CROP  P18 P18_c01.jpg scan_box=1644,1442,1747,1526 size=700x571
2026-12-02 08:22:41 UTC  CROP  P22 P22_c01.jpg scan_box=513,1947,672,2023 size=700x335
2026-12-02 08:22:41 UTC  CROP  P23 P23_c01.jpg scan_box=675,2064,899,2182 size=700x369
2026-12-02 08:22:41 UTC  CROP  P24 P24_c01.jpg scan_box=951,2236,1109,2353 size=700x518
2026-12-02 08:22:41 UTC  CROP  P27 P27_c01.jpg scan_box=19,232,182,394 size=700x696 on=G01
2026-12-02 08:23:39 UTC  READINGS  places=19 letters=38 seen_sha256=b0426c59b71256ad4fe6b2ef109957932fa73987c5701e3728a53db9387879c5
2026-12-02 08:25:16 UTC  CROP  P27 P27_c02.jpg scan_box=1122,1162,1182,1274 size=375x700 on=G02
2026-12-02 08:25:16 UTC  CROP  P17 P17_c02.jpg scan_box=1230,1437,1508,1499 size=700x156
2026-12-02 08:25:16 UTC  CROP  P23 P23_c02.jpg scan_box=974,1811,1123,1893 size=700x385 on=G04
2026-12-02 08:25:17 UTC  CROP  P05 P05_c03.jpg scan_box=1212,296,1268,343 size=700x588
2026-12-02 08:25:17 UTC  CROP  X01 X01_c01.jpg scan_box=631,170,746,247 size=700x469 on=G01
2026-12-02 08:27:32 UTC  APPLY  places=19 changed=6 page_sha256=2f5fc293db0b198080b53d5ef0c10392ddf5bde4b0c9e8fdc3dcea4cda0f5c5f answers_sha256=152dedf047729db3dc3ee779a8c54cd1d19c9aaf980fed721fcb3f58cf96463a unknown_commands=0
2026-12-02 08:27:32 UTC  DONE  all conditions hold
2026-12-02 09:14:12 UTC  DONE  all conditions hold
```
