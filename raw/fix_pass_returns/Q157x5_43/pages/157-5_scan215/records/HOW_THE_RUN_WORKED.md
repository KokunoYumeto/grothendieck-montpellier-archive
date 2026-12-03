# How the run worked: Q157x5_43_157-5_215

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_43_157-5_215

Page: cote 157-5, scan 215. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:34 UTC.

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
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:35 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=24
2026-12-03 15:22:48 UTC  CROP  P01 P01_c01.jpg scan_box=688,43,905,128 size=700x274
2026-12-03 15:22:49 UTC  CROP  P01 P01_c02.jpg scan_box=680,145,947,249 size=700x273
2026-12-03 15:22:49 UTC  CROP  P04 P04_c01.jpg scan_box=896,451,1049,556 size=700x480
2026-12-03 15:22:50 UTC  CROP  P06 P06_c01.jpg scan_box=1232,512,1661,680 size=700x274
2026-12-03 15:22:50 UTC  CROP  P08 P08_c01.jpg scan_box=886,630,1329,739 size=700x172
2026-12-03 15:22:51 UTC  CROP  P13 P13_c01.jpg scan_box=613,1100,1060,1242 size=700x222 on=G03
2026-12-03 15:22:51 UTC  CROP  P14 P14_c01.jpg scan_box=1240,1039,1632,1269 size=700x411 on=G03
2026-12-03 15:22:52 UTC  CROP  P15 P15_c01.jpg scan_box=1345,1124,1617,1227 size=700x265 on=G03
2026-12-03 15:22:53 UTC  CROP  P16 P16_c01.jpg scan_box=1229,1374,1629,1473 size=700x173
2026-12-03 15:22:53 UTC  CROP  P18 P18_c01.jpg scan_box=1495,1576,1672,1637 size=700x241 on=G04
2026-12-03 15:22:54 UTC  CROP  P19 P19_c01.jpg scan_box=532,1772,636,1826 size=700x363
2026-12-03 15:22:54 UTC  CROP  P20 P20_c01.jpg scan_box=520,1830,787,1920 size=700x236
2026-12-03 15:22:55 UTC  CROP  P21 P21_c01.jpg scan_box=321,2028,570,2110 size=700x231
2026-12-03 15:22:55 UTC  CROP  P23 P23_c01.jpg scan_box=345,2106,697,2236 size=700x259
2026-12-03 15:22:55 UTC  CROP  P24 P24_c01.jpg scan_box=324,2231,465,2299 size=700x338
2026-12-03 15:24:16 UTC  READINGS  places=14 letters=14 seen_sha256=92baf6309100d2e7f240b9a41e22b2f387217813afb432344e8500628b37e5e6
2026-12-03 15:27:34 UTC  APPLY  places=14 changed=7 page_sha256=8f653bf23c04642264998ca4b3c91ad3fc9c6961fe8088c11a914ff31732f1a8 answers_sha256=2f638e04bc74e8a80d2f96bb5717e05511913e802da53d231689fefc8faa0b87 unknown_commands=0
2026-12-03 15:27:34 UTC  DONE  all conditions hold
```
