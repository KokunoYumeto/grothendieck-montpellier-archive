# How the run worked: Q157x5_17_157-5_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_17_157-5_086

Page: cote 157-5, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:56 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=16
2026-12-03 15:47:00 UTC  CROP  P01 P01_c01.jpg scan_box=1000,87,1146,164 size=700x369
2026-12-03 15:47:00 UTC  CROP  P05 P05_c01.jpg scan_box=926,860,1071,991 size=700x632
2026-12-03 15:47:00 UTC  CROP  P06 P06_c01.jpg scan_box=1221,990,1528,1123 size=700x303
2026-12-03 15:47:01 UTC  CROP  P07 P07_c01.jpg scan_box=348,1158,407,1231 size=566x700
2026-12-03 15:47:01 UTC  CROP  P08 P08_c01.jpg scan_box=406,1150,480,1251 size=513x700
2026-12-03 15:47:02 UTC  CROP  P09 P09_c01.jpg scan_box=294,1321,491,1421 size=700x355 on=G03
2026-12-03 15:47:02 UTC  CROP  P10 P10_c01.jpg scan_box=1290,1248,1480,1334 size=700x317
2026-12-03 15:47:02 UTC  CROP  P11 P11_c01.jpg scan_box=1383,1297,1644,1404 size=700x287
2026-12-03 15:47:02 UTC  CROP  P14 P14_c01.jpg scan_box=474,1932,801,2029 size=700x208
2026-12-03 15:47:03 UTC  CROP  P14 P14_c02.jpg scan_box=860,1900,1040,1989 size=700x346
2026-12-03 15:47:03 UTC  CROP  P15 P15_c01.jpg scan_box=1174,2012,1595,2129 size=700x195
2026-12-03 15:48:08 UTC  CROP  P15 P15_c02.jpg scan_box=1456,2024,1599,2124 size=700x490
2026-12-03 15:48:30 UTC  READINGS  places=10 letters=10 seen_sha256=a6329812100a3d9b2ac0d2d438dfc02a6a1546251477961621fdb1e9b50fae4a
2026-12-03 15:49:46 UTC  APPLY  places=10 changed=8 page_sha256=0a6f66643508c4805de5b98a0aeda1d9273b413f3712e0399f20bb965d5aba66 answers_sha256=caea2a2940613a7b8cbe672e46069a9b4f4f5598d1abfe2e8d271e526b7d4ca5 unknown_commands=0
2026-12-03 15:49:46 UTC  DONE  all conditions hold
2026-12-03 16:08:16 UTC  DONE  all conditions hold
```
