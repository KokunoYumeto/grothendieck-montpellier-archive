# How the run worked: Q157x2_78_157-2_391

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_78_157-2_391

Page: cote 157-2, scan 391. Written by tools/done.py from out/progress.log, 2026-12-03 16:22:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:12:44 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=17
2026-12-03 16:13:26 UTC  CROP  P01 P01_c01.jpg scan_box=695,27,792,104 size=700x556
2026-12-03 16:13:26 UTC  CROP  P02 P02_c01.jpg scan_box=374,96,628,157 size=700x168
2026-12-03 16:13:27 UTC  CROP  P04 P04_c01.jpg scan_box=1497,277,1662,359 size=700x348
2026-12-03 16:13:27 UTC  CROP  P06 P06_c01.jpg scan_box=396,549,554,646 size=700x430
2026-12-03 16:13:27 UTC  CROP  P07 P07_c01.jpg scan_box=563,652,694,754 size=700x545
2026-12-03 16:13:27 UTC  CROP  P07 P07_c02.jpg scan_box=958,635,1151,731 size=700x348
2026-12-03 16:13:27 UTC  CROP  P07 P07_c03.jpg scan_box=858,669,954,716 size=700x343
2026-12-03 16:13:27 UTC  CROP  P08 P08_c01.jpg scan_box=355,931,614,1029 size=700x265
2026-12-03 16:13:28 UTC  CROP  P09 P09_c01.jpg scan_box=1001,991,1165,1068 size=700x329
2026-12-03 16:13:28 UTC  CROP  P12 P12_c01.jpg scan_box=282,1753,562,1830 size=700x192
2026-12-03 16:13:28 UTC  CROP  P14 P14_c01.jpg scan_box=315,1943,452,2043 size=700x511
2026-12-03 16:13:28 UTC  CROP  P15 P15_c01.jpg scan_box=1190,1891,1471,2004 size=700x281
2026-12-03 16:13:28 UTC  CROP  P16 P16_c01.jpg scan_box=307,2267,442,2338 size=700x368
2026-12-03 16:14:40 UTC  READINGS  places=11 letters=11 seen_sha256=2c60e7a30c4aa56e0437bde386ea3191aaded5763b4c609e4989f48d47906c6b
2026-12-03 16:15:56 UTC  CROP  P07 P07_c04.jpg scan_box=1258,613,1404,711 size=700x470
2026-12-03 16:16:37 UTC  APPLY  places=11 changed=10 page_sha256=748054ce1027ffb4ec5567e41561e3bcd83a6e6b147ab35e17e7b013bf924d9e answers_sha256=777b4c09718497739a6aefabc96e3dc6f4edb2b38be2d7ba5591a002256f05b2 unknown_commands=0
2026-12-03 16:16:37 UTC  DONE  all conditions hold
2026-12-03 16:22:54 UTC  DONE  all conditions hold
```
