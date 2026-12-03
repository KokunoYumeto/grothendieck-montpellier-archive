# How the run worked: Q157x5_52_157-5_264

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_52_157-5_264

Page: cote 157-5, scan 264. Written by tools/done.py from out/progress.log, 2026-12-03 16:14:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:02:45 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=20
2026-12-03 16:03:59 UTC  CROP  P01 P01_c01.jpg scan_box=1011,90,1114,193 size=700x700
2026-12-03 16:03:59 UTC  CROP  P02 P02_c01.jpg scan_box=800,144,928,256 size=700x612
2026-12-03 16:03:59 UTC  CROP  P04 P04_c01.jpg scan_box=1419,213,1674,337 size=700x340
2026-12-03 16:04:00 UTC  CROP  P07 P07_c01.jpg scan_box=355,629,451,720 size=700x664
2026-12-03 16:04:00 UTC  CROP  P12 P12_c01.jpg scan_box=1020,1127,1223,1230 size=700x355
2026-12-03 16:04:00 UTC  CROP  P13 P13_c01.jpg scan_box=663,1237,774,1350 size=688x700
2026-12-03 16:04:00 UTC  CROP  P16 P16_c01.jpg scan_box=1329,1516,1440,1642 size=617x700
2026-12-03 16:04:01 UTC  CROP  P20 P20_c01.jpg scan_box=984,2143,1119,2254 size=700x576
2026-12-03 16:05:28 UTC  READINGS  places=8 letters=8 seen_sha256=46e31f803b6737f5fcc499324448be31a0178961fe862009a648273e98f9ec49
2026-12-03 16:06:21 UTC  CROP  X01 X01_c01.jpg scan_box=260,196,357,259 size=700x455 on=G01
2026-12-03 16:06:40 UTC  CROP  X02 X02_c01.jpg scan_box=643,980,732,1052 size=700x566 on=G02
2026-12-03 16:06:40 UTC  CROP  X03 X03_c01.jpg scan_box=1349,941,1457,1042 size=700x655 on=G03
2026-12-03 16:06:40 UTC  CROP  X04 X04_c01.jpg scan_box=344,1386,443,1474 size=700x622 on=G03
2026-12-03 16:12:01 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 16:12:54 UTC  APPLY  places=8 changed=12 page_sha256=36a4f0ebad1bc1b3a25046be16208ca63b4bf8bcec4eddaf7642990ec5f89c92 answers_sha256=39a2551128076509932878f37245f2ce07501d288dc472351569d05f8a9613e2 unknown_commands=0
2026-12-03 16:12:55 UTC  DONE  all conditions hold
2026-12-03 16:14:24 UTC  DONE  all conditions hold
```
