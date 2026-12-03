# How the run worked: Q157x4_10_157-4_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_10_157-4_048

Page: cote 157-4, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 7 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:02:34 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=8
2026-12-03 16:03:15 UTC  CROP  P01 P01_c01.jpg scan_box=941,200,1078,262 size=700x317
2026-12-03 16:03:15 UTC  CROP  P02 P02_c01.jpg scan_box=1350,501,1611,594 size=700x249
2026-12-03 16:03:15 UTC  CROP  P03 P03_c01.jpg scan_box=812,634,926,754 size=665x700
2026-12-03 16:03:16 UTC  CROP  P04 P04_c01.jpg scan_box=1417,1304,1585,1403 size=700x413
2026-12-03 16:03:16 UTC  CROP  P05 P05_c01.jpg scan_box=456,1725,608,1835 size=700x507
2026-12-03 16:03:16 UTC  CROP  P06 P06_c01.jpg scan_box=427,2127,575,2217 size=700x426
2026-12-03 16:03:16 UTC  CROP  P07 P07_c01.jpg scan_box=266,2228,385,2301 size=700x429
2026-12-03 16:04:12 UTC  READINGS  places=7 letters=7 seen_sha256=161a1b49b91d0689df1dc0f41a035dcd776003c6dd38b954aa06be31bc450a9e
2026-12-03 16:05:14 UTC  CROP  X01 X01_c01.jpg scan_box=1108,707,1212,789 size=700x552 on=G02
2026-12-03 16:05:14 UTC  CROP  P04 P04_c02.jpg scan_box=970,1342,1128,1426 size=700x372
2026-12-03 16:06:55 UTC  APPLY  places=7 changed=8 page_sha256=31bf3a26dc49cecce2420a74e3e9310d19367a9f4a173f10900cc2929248a98d answers_sha256=0c521a3e096beb97765043b1847c04fcbf35cf8c23cf79c683c3daeee9853606 unknown_commands=0
2026-12-03 16:06:55 UTC  DONE  all conditions hold
```
