# How the run worked: Q157x5a_18_157-5_617

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_18_157-5_617

Page: cote 157-5, scan 617. Written by tools/done.py from out/progress.log, 2026-12-03 17:12:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:05:08 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=22
2026-12-03 17:06:26 UTC  CROP  P01 P01_c01.jpg scan_box=1260,68,1386,143 size=700x417
2026-12-03 17:06:27 UTC  CROP  P02 P02_c01.jpg scan_box=209,418,614,547 size=700x223
2026-12-03 17:06:27 UTC  CROP  P05 P05_c01.jpg scan_box=1171,746,1341,836 size=700x371
2026-12-03 17:06:27 UTC  CROP  P05 P05_c02.jpg scan_box=250,883,545,998 size=700x273
2026-12-03 17:06:27 UTC  CROP  P09 P09_c01.jpg scan_box=1390,1064,1536,1154 size=700x432 on=G04
2026-12-03 17:06:27 UTC  CROP  P12 P12_c01.jpg scan_box=1216,1179,1377,1261 size=700x357 on=G05
2026-12-03 17:06:28 UTC  CROP  P15 P15_c01.jpg scan_box=552,1491,731,1593 size=700x399
2026-12-03 17:06:28 UTC  CROP  P16 P16_c01.jpg scan_box=1383,1448,1468,1542 size=633x700
2026-12-03 17:06:28 UTC  CROP  P18 P18_c01.jpg scan_box=280,1705,370,1789 size=700x653
2026-12-03 17:06:28 UTC  CROP  P19 P19_c01.jpg scan_box=603,1852,991,2016 size=700x296
2026-12-03 17:06:29 UTC  CROP  P20 P20_c01.jpg scan_box=290,2078,414,2165 size=700x491
2026-12-03 17:06:29 UTC  CROP  P24 P24_c01.jpg scan_box=19,1124,466,1759 size=493x700 on=page.jpg
2026-12-03 17:07:06 UTC  CROP  P24 P24_c02.jpg scan_box=187,1052,518,1452 size=579x700 on=page.jpg
2026-12-03 17:09:05 UTC  READINGS  places=11 letters=11 seen_sha256=0a2c56f5a71faa41c7155545687e6c769502bb08f55541dee90f22cae94a68e0
2026-12-03 17:10:57 UTC  CROP-REFUSED  P19 used=13 cap=13
2026-12-03 17:12:21 UTC  APPLY  places=11 changed=8 page_sha256=b8680456ee81fc423d7d70bb3e883b8dc34f11c11d0cdaf883fd64f5fef1e16b answers_sha256=dd859da7ad8910be8c46d1780239d8e63b87915740266e5dc3a52d0591462c00 unknown_commands=0
2026-12-03 17:12:21 UTC  DONE  all conditions hold
```
