# How the run worked: Q64_28_64_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_28_64_097

Page: cote 64, scan 97. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P05 (none (G01 x0.84)).

## The log

```
2026-12-03 15:28:12 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=16
2026-12-03 15:29:23 UTC  CROP  P01 P01_c01.jpg scan_box=512,121,1091,223 size=700x123
2026-12-03 15:29:23 UTC  CROP  P01 P01_c02.jpg scan_box=718,205,1097,309 size=700x192
2026-12-03 15:29:23 UTC  CROP  P01 P01_c03.jpg scan_box=1183,205,1677,310 size=700x149
2026-12-03 15:29:24 UTC  CROP  P03 P03_c01.jpg scan_box=401,429,632,536 size=700x324
2026-12-03 15:29:24 UTC  CROP  P03 P03_c02.jpg scan_box=750,409,1055,526 size=700x269
2026-12-03 15:29:24 UTC  CROP  P07 P07_c01.jpg scan_box=693,718,1174,821 size=700x150
2026-12-03 15:29:24 UTC  CROP  P07 P07_c02.jpg scan_box=1167,699,1591,803 size=700x172
2026-12-03 15:29:25 UTC  CROP  P07 P07_c03.jpg scan_box=807,837,1316,944 size=700x147
2026-12-03 15:29:25 UTC  CROP  P08 P08_c01.jpg scan_box=494,1153,978,1278 size=700x181
2026-12-03 15:29:25 UTC  CROP  P09 P09_c01.jpg scan_box=502,1383,865,1609 size=700x436
2026-12-03 15:29:25 UTC  CROP  P09 P09_c02.jpg scan_box=871,1301,1571,1423 size=700x122
2026-12-03 15:29:26 UTC  CROP  P09 P09_c03.jpg scan_box=879,1455,1290,1616 size=700x274
2026-12-03 15:29:26 UTC  CROP  P10 P10_c01.jpg scan_box=462,1756,817,1958 size=700x398
2026-12-03 15:29:26 UTC  CROP  P10 P10_c02.jpg scan_box=859,1709,1291,1823 size=700x185
2026-12-03 15:29:26 UTC  CROP  P11 P11_c01.jpg scan_box=488,2024,1068,2156 size=700x159
2026-12-03 15:29:27 UTC  CROP  P11 P11_c02.jpg scan_box=659,2113,1353,2226 size=700x114
2026-12-03 15:29:27 UTC  CROP  P14 P14_c01.jpg scan_box=733,2274,1008,2341 size=700x171
2026-12-03 15:29:27 UTC  CROP  P15 P15_c01.jpg scan_box=1134,2254,1228,2341 size=700x648
2026-12-03 15:29:28 UTC  CROP  P16 P16_c01.jpg scan_box=1526,2256,1655,2339 size=700x450
2026-12-03 15:29:28 UTC  CROP  P18 P18_c01.jpg scan_box=35,1496,361,1730 size=700x502
2026-12-03 15:31:14 UTC  READINGS  places=12 letters=24 seen_sha256=768ce1b1e6a387dd0d38808009b80caa7d08e68b9bf558f93ea1e7e4b9c7b455
2026-12-03 15:33:38 UTC  APPLY  places=12 changed=8 page_sha256=23916d3d456032d3089b0db18360b3b3e471044e370daa3f7b2c61de339e07ce answers_sha256=5b44912f61088c6db39c8302c20b2338eaf9f43d536280af734fa11a4af3f1ba unknown_commands=0
2026-12-03 15:33:38 UTC  DONE  all conditions hold
```
