# How the run worked: Q157x2_76_157-2_379

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_76_157-2_379

Page: cote 157-2, scan 379. Written by tools/done.py from out/progress.log, 2026-12-03 18:17:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:13:01 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=16
2026-12-03 18:13:59 UTC  CROP  P01 P01_c01.jpg scan_box=629,23,756,135 size=700x617 on=page.jpg
2026-12-03 18:14:00 UTC  CROP  P02 P02_c01.jpg scan_box=437,203,739,298 size=700x220
2026-12-03 18:14:00 UTC  CROP  P02 P02_c02.jpg scan_box=1078,199,1165,264 size=700x523
2026-12-03 18:14:00 UTC  CROP  P03 P03_c01.jpg scan_box=537,438,767,545 size=700x326
2026-12-03 18:14:00 UTC  CROP  P03 P03_c02.jpg scan_box=930,438,1279,536 size=700x197
2026-12-03 18:14:00 UTC  CROP  P05 P05_c01.jpg scan_box=1505,640,1654,720 size=700x376
2026-12-03 18:14:00 UTC  CROP  P10 P10_c01.jpg scan_box=212,1382,596,1469 size=700x159
2026-12-03 18:14:01 UTC  CROP  P12 P12_c01.jpg scan_box=1426,1878,1528,1981 size=693x700
2026-12-03 18:14:01 UTC  CROP  P13 P13_c01.jpg scan_box=1072,1964,1426,2038 size=700x146
2026-12-03 18:14:01 UTC  CROP  P16 P16_c01.jpg scan_box=1180,2223,1596,2332 size=700x183
2026-12-03 18:14:43 UTC  READINGS  places=8 letters=8 seen_sha256=b72153fb8f4e1c445d37fd05180f56b70415299776ba53cfc9af9fcc5ec07c90
2026-12-03 18:16:56 UTC  CROP  P02 P02_c03.jpg scan_box=231,121,533,269 size=700x343
2026-12-03 18:17:41 UTC  APPLY  places=8 changed=6 page_sha256=9185c70b519f504d6e062d930840d23edb142acd55a94de9cdb3236e8054b09b answers_sha256=b73a41d60ac97bae86e19c3c4c189d7e66356861761dd28c692df7dec08f4911 unknown_commands=0
2026-12-03 18:17:41 UTC  DONE  all conditions hold
```
