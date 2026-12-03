# How the run worked: Q157x3_42_157-3_211

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_42_157-3_211

Page: cote 157-3, scan 211. Written by tools/done.py from out/progress.log, 2026-12-03 17:25:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:21:07 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=16
2026-12-03 17:22:00 UTC  CROP  P01 P01_c01.jpg scan_box=546,374,753,457 size=700x281
2026-12-03 17:22:00 UTC  CROP  P03 P03_c01.jpg scan_box=1165,440,1280,523 size=700x505
2026-12-03 17:22:00 UTC  CROP  P10 P10_c01.jpg scan_box=948,1263,1038,1329 size=700x513
2026-12-03 17:22:00 UTC  CROP  P10 P10_c02.jpg scan_box=990,1302,1099,1362 size=700x385
2026-12-03 17:22:00 UTC  CROP  P11 P11_c01.jpg scan_box=1028,1463,1144,1548 size=700x513
2026-12-03 17:22:01 UTC  CROP  P15 P15_c01.jpg scan_box=1299,1762,1541,1874 size=700x324
2026-12-03 17:22:01 UTC  CROP  P16 P16_c01.jpg scan_box=1230,1990,1324,2085 size=693x700
2026-12-03 17:22:51 UTC  READINGS  places=6 letters=6 seen_sha256=2475f4f2e09996cc0c6b53b43f405c5c544f6eaaadf02e17e01d16a675556e7d
2026-12-03 17:24:06 UTC  CROP  X01 X01_c01.jpg scan_box=1444,340,1534,413 size=700x568 on=G01
2026-12-03 17:24:06 UTC  CROP  X02 X02_c01.jpg scan_box=599,895,687,959 size=700x509 on=G02
2026-12-03 17:24:06 UTC  CROP  X03 X03_c01.jpg scan_box=963,1688,1073,1770 size=700x522 on=G03
2026-12-03 17:24:06 UTC  CROP  X04 X04_c01.jpg scan_box=1008,1791,1119,1866 size=700x473 on=G03
2026-12-03 17:25:02 UTC  APPLY  places=6 changed=9 page_sha256=414a4b2b070437002b671d0ef1ee95535fe515d8b2f1ed964e31336167b9aed1 answers_sha256=272a691fd159be37d6d83875691dc845e3e197c48b0b7834e3f394bc93083b86 unknown_commands=0
2026-12-03 17:25:02 UTC  DONE  all conditions hold
2026-12-03 17:25:27 UTC  DONE  all conditions hold
```
