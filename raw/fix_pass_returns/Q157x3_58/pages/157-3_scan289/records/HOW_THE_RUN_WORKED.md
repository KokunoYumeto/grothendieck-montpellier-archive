# How the run worked: Q157x3_58_157-3_289

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_58_157-3_289

Page: cote 157-3, scan 289. Written by tools/done.py from out/progress.log, 2026-12-03 20:15:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:10:46 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=14
2026-12-03 20:10:55 UTC  CROP  P01 P01_c01.jpg scan_box=506,64,924,295 size=700x387
2026-12-03 20:10:55 UTC  CROP  P02 P02_c01.jpg scan_box=1031,319,1228,401 size=700x291
2026-12-03 20:10:55 UTC  CROP  P04 P04_c01.jpg scan_box=873,615,1272,816 size=700x353
2026-12-03 20:10:55 UTC  CROP  P04 P04_c02.jpg scan_box=1228,575,1625,673 size=700x173
2026-12-03 20:10:55 UTC  CROP  P08 P08_c01.jpg scan_box=1319,1401,1661,1514 size=700x231
2026-12-03 20:10:55 UTC  CROP  P09 P09_c01.jpg scan_box=738,1635,1064,1721 size=700x185
2026-12-03 20:10:55 UTC  CROP  P10 P10_c01.jpg scan_box=1383,1836,1575,1920 size=700x306
2026-12-03 20:10:55 UTC  CROP  P11 P11_c01.jpg scan_box=999,1953,1181,2045 size=700x354
2026-12-03 20:10:55 UTC  CROP  P13 P13_c01.jpg scan_box=662,2138,1078,2254 size=700x195
2026-12-03 20:10:55 UTC  CROP  P12 P12_c01.jpg scan_box=1338,1881,1597,1996 size=700x311
2026-12-03 20:10:56 UTC  CROP  P05 P05_c01.jpg scan_box=561,911,862,1143 size=700x540
2026-12-03 20:11:10 UTC  READINGS  places=8 letters=8 seen_sha256=c96b353ae60f581961de3580bd9b63b17a4902d8a82664c0446eded12a9810c2
2026-12-03 20:11:16 UTC  CROP  X01 X01_c01.jpg scan_box=1130,2218,1525,2330 size=700x198 on=G04
2026-12-03 20:11:45 UTC  APPLY  places=8 changed=5 page_sha256=4edb1d7a92e35ee992fdf548ad4711d21069a0b6993246fdc449b4d5d10809e5 answers_sha256=e8e4c761530670d2fb6d3fd72f07ff8ee5f8ea6189cd2ad923027a0ca43f419d unknown_commands=0
2026-12-03 20:11:45 UTC  DONE  all conditions hold
2026-12-03 20:15:22 UTC  DONE  all conditions hold
```
