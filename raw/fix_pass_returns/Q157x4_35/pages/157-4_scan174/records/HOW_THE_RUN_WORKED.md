# How the run worked: Q157x4_35_157-4_174

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_35_157-4_174

Page: cote 157-4, scan 174. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:26 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=22
2026-12-03 15:17:11 UTC  CROP  P01 P01_c01.jpg scan_box=431,219,711,518 size=656x700 on=page.jpg
2026-12-03 15:17:12 UTC  CROP  P01 P01_c02.jpg scan_box=982,314,1141,378 size=700x282
2026-12-03 15:17:12 UTC  CROP  P02 P02_c01.jpg scan_box=844,677,1030,753 size=700x286
2026-12-03 15:17:13 UTC  CROP  P03 P03_c01.jpg scan_box=734,788,883,859 size=700x334
2026-12-03 15:17:13 UTC  CROP  P04 P04_c01.jpg scan_box=1174,772,1311,839 size=700x342
2026-12-03 15:17:13 UTC  CROP  P05 P05_c01.jpg scan_box=728,892,888,969 size=700x337
2026-12-03 15:17:13 UTC  CROP  P06 P06_c01.jpg scan_box=960,880,1168,966 size=700x289
2026-12-03 15:17:13 UTC  CROP  P07 P07_c01.jpg scan_box=990,937,1665,1234 size=700x308
2026-12-03 15:17:14 UTC  CROP  P08 P08_c01.jpg scan_box=1036,1256,1195,1326 size=700x308
2026-12-03 15:17:14 UTC  CROP  P10 P10_c01.jpg scan_box=996,1363,1128,1435 size=700x382
2026-12-03 15:17:14 UTC  CROP  P11 P11_c01.jpg scan_box=1250,1329,1620,1424 size=700x180
2026-12-03 15:17:14 UTC  CROP  P12 P12_c01.jpg scan_box=890,1567,1055,1655 size=700x373
2026-12-03 15:17:15 UTC  CROP  P18 P18_c01.jpg scan_box=280,2082,723,2237 size=700x245
2026-12-03 15:17:15 UTC  CROP  P21 P21_c01.jpg scan_box=1034,2079,1310,2210 size=700x332
2026-12-03 15:17:15 UTC  CROP  P22 P22_c01.jpg scan_box=627,2274,987,2346 size=700x140
2026-12-03 15:18:57 UTC  READINGS  places=14 letters=14 seen_sha256=53633c2c113b9d12ff868b892b41e320d8843056ca2d716dea6ba4078cd257ab
2026-12-03 15:22:25 UTC  APPLY  places=14 changed=9 page_sha256=a43a44e9df01bb4660fd6d008dd89a137f4581a9f85eb70e4157132d62d79a06 answers_sha256=d5fb6d062af7c21e0ab3e163bd0999a12772fe582ed595be68f1b22497da80f8 unknown_commands=0
2026-12-03 15:22:25 UTC  DONE  all conditions hold
```
