# How the run worked: Q157x5a_12_157-5_586

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_12_157-5_586

Page: cote 157-5, scan 586. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:13 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=7
2026-12-03 15:38:13 UTC  CROP  P01 P01_c01.jpg scan_box=1380,2223,1558,2339 size=700x456 on=G03
2026-12-03 15:38:13 UTC  CROP  P01 P01_c02.jpg scan_box=198,2190,397,2327 size=700x482 on=G03
2026-12-03 15:38:13 UTC  CROP  P02 P02_c01.jpg scan_box=943,2015,1301,2118 size=700x201 on=G03
2026-12-03 15:38:14 UTC  CROP  P04 P04_c01.jpg scan_box=825,1457,1037,1635 size=700x588 on=G02
2026-12-03 15:38:14 UTC  CROP  P05 P05_c01.jpg scan_box=600,1125,1254,1387 size=700x280 on=G01
2026-12-03 15:38:14 UTC  CROP  P06 P06_c01.jpg scan_box=693,971,1254,1118 size=700x183 on=G01
2026-12-03 15:38:15 UTC  CROP  P07 P07_c01.jpg scan_box=271,665,576,858 size=700x443 on=G01
2026-12-03 15:38:15 UTC  CROP  P07 P07_c02.jpg scan_box=275,823,828,1011 size=700x238 on=G01
2026-12-03 15:39:14 UTC  READINGS  places=6 letters=6 seen_sha256=960180f45aa768aef88f3347048541a4b28064485801725f68ab6f6e0d7a08e4
2026-12-03 15:41:06 UTC  APPLY  places=6 changed=6 page_sha256=4e91c30c3c2638ea7059421e3648634452d31a647e0a8cfe795b070fc0f3db9d answers_sha256=fd8a42a2b39cb04b8069d69eecc000e8c7033131d9ecc8c8aa341d1020d203a6 unknown_commands=0
2026-12-03 15:41:06 UTC  DONE  all conditions hold
2026-12-03 16:00:43 UTC  DONE  all conditions hold
```
