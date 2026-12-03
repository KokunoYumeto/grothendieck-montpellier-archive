# How the run worked: Q157x4_69_157-4_348

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_69_157-4_348

Page: cote 157-4, scan 348. Written by tools/done.py from out/progress.log, 2026-12-03 17:40:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:14:53 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=24
2026-12-03 17:16:25 UTC  CROP  P02 P02_c01.jpg scan_box=636,106,882,216 size=700x313
2026-12-03 17:16:25 UTC  CROP  P03 P03_c01.jpg scan_box=417,218,652,294 size=700x226
2026-12-03 17:16:25 UTC  CROP  P04 P04_c01.jpg scan_box=1329,202,1534,311 size=700x372
2026-12-03 17:16:26 UTC  CROP  P05 P05_c01.jpg scan_box=259,322,366,395 size=700x478
2026-12-03 17:16:26 UTC  CROP  P06 P06_c01.jpg scan_box=932,308,1208,375 size=700x170
2026-12-03 17:16:26 UTC  CROP  P07 P07_c01.jpg scan_box=1468,497,1638,577 size=700x329
2026-12-03 17:16:26 UTC  CROP  P08 P08_c01.jpg scan_box=249,679,638,807 size=700x230
2026-12-03 17:16:27 UTC  CROP  P09 P09_c01.jpg scan_box=1348,687,1511,773 size=700x369
2026-12-03 17:16:27 UTC  CROP  P12 P12_c01.jpg scan_box=564,1068,771,1165 size=700x328
2026-12-03 17:16:27 UTC  CROP  P16 P16_c01.jpg scan_box=302,1317,597,1398 size=700x192
2026-12-03 17:16:27 UTC  CROP  P17 P17_c01.jpg scan_box=1290,1371,1531,1442 size=700x206
2026-12-03 17:16:27 UTC  CROP  P20 P20_c01.jpg scan_box=313,1830,447,1925 size=700x496
2026-12-03 17:16:28 UTC  CROP  P23 P23_c01.jpg scan_box=629,2095,1134,2227 size=700x183
2026-12-03 17:16:28 UTC  CROP  P24 P24_c01.jpg scan_box=1352,2231,1656,2320 size=700x205
2026-12-03 17:18:04 UTC  CROP  P23 P23_c02.jpg scan_box=740,2102,830,2175 size=700x568
2026-12-03 17:18:04 UTC  CROP  X01 X01_c01.jpg scan_box=709,1652,1044,1767 size=700x240 on=G04
2026-12-03 17:19:14 UTC  READINGS  places=14 letters=14 seen_sha256=f72f52b4a1cb2f05b774a9a845231c9094e3aab55bd63b4c378f21e0f98d09a1
2026-12-03 17:21:19 UTC  CROP  X02 X02_c01.jpg scan_box=988,709,1093,807 size=700x653 on=G02
2026-12-03 17:28:57 UTC  APPLY  places=14 changed=15 page_sha256=5dd38e7d6a2cc605e4a6122f7d7da4ef95e105549a3db07cdbab70b7ec610a73 answers_sha256=dc18a5861daf3a8b501ac5efdc749e6372762ded40079eaefb17b7ba8f297b4c unknown_commands=0
2026-12-03 17:28:57 UTC  DONE  all conditions hold
2026-12-03 17:40:32 UTC  DONE  all conditions hold
```
