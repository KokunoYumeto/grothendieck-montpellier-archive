# How the run worked: Q157x5_53_157-5_269

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_53_157-5_269

Page: cote 157-5, scan 269. Written by tools/done.py from out/progress.log, 2026-12-03 17:34:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:18:33 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=23
2026-12-03 17:20:29 UTC  CROP  P03 P03_c01.jpg scan_box=1306,144,1469,239 size=700x408
2026-12-03 17:20:29 UTC  CROP  P03 P03_c02.jpg scan_box=1517,177,1610,260 size=700x625
2026-12-03 17:20:30 UTC  CROP  P04 P04_c01.jpg scan_box=404,259,508,334 size=700x505
2026-12-03 17:20:30 UTC  CROP  P06 P06_c01.jpg scan_box=931,326,1326,414 size=700x156
2026-12-03 17:20:30 UTC  CROP  P07 P07_c01.jpg scan_box=1002,422,1099,502 size=700x577
2026-12-03 17:20:30 UTC  CROP  P10 P10_c01.jpg scan_box=965,687,1175,777 size=700x300
2026-12-03 17:20:31 UTC  CROP  P10 P10_c02.jpg scan_box=1189,700,1449,786 size=700x232
2026-12-03 17:20:31 UTC  CROP  P11 P11_c01.jpg scan_box=209,988,576,1101 size=700x216
2026-12-03 17:20:31 UTC  CROP  P13 P13_c01.jpg scan_box=638,1241,974,1337 size=700x200
2026-12-03 17:20:31 UTC  CROP  P17 P17_c01.jpg scan_box=794,1619,992,1735 size=700x410
2026-12-03 17:20:31 UTC  CROP  P18 P18_c01.jpg scan_box=488,1871,594,1926 size=700x363
2026-12-03 17:20:32 UTC  CROP  P19 P19_c01.jpg scan_box=1410,1814,1480,1915 size=485x700
2026-12-03 17:20:32 UTC  CROP  P23 P23_c01.jpg scan_box=1134,2183,1577,2342 size=700x251
2026-12-03 17:20:32 UTC  CROP  P24 P24_c01.jpg scan_box=3,391,419,858 size=624x700 on=page.jpg
2026-12-03 17:20:32 UTC  CROP  P24 P24_c02.jpg scan_box=79,652,364,892 size=700x589
2026-12-03 17:23:00 UTC  CROP  P24 P24_c03.jpg scan_box=155,708,589,1268 size=542x700
2026-12-03 17:24:17 UTC  READINGS  places=12 letters=12 seen_sha256=502e4b0b8bcda58211706b8544544ad362f93e6d982abca371698690721b68f0
2026-12-03 17:29:55 UTC  CROP  X01 X01_c01.jpg scan_box=246,1189,491,1288 size=700x283 on=G03
2026-12-03 17:32:39 UTC  APPLY  places=12 changed=12 page_sha256=89df867cbbc2f96f2ca8ccf84ca23a19aa4d531adb62123f7fcf240bc750bd02 answers_sha256=7e7e1082937f4403d9887cb5b4b2ce45d2ad21ce4ab7f2c2a2ae7d73dae66b42 unknown_commands=0
2026-12-03 17:32:40 UTC  DONE  all conditions hold
2026-12-03 17:33:58 UTC  APPLY  places=12 changed=12 page_sha256=89df867cbbc2f96f2ca8ccf84ca23a19aa4d531adb62123f7fcf240bc750bd02 answers_sha256=4fb70fea82d384c825e825fb37f6d53c9dba8c4a1801f72344c1f0b0260f069e unknown_commands=0
2026-12-03 17:33:58 UTC  DONE  all conditions hold
2026-12-03 17:34:29 UTC  DONE  all conditions hold
```
