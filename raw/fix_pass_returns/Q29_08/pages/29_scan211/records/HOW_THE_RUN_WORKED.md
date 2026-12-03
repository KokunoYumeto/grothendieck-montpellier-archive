# How the run worked: Q29_08_29_211

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_08_29_211

Page: cote 29, scan 211. Written by tools/done.py from out/progress.log, 2026-12-03 14:13:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |

Changed without a close-up: P12 (none (G01 x0.85)).

## The log

```
2026-12-03 14:05:04 UTC  PLACES  places=16 pictures=5 his=1 placed_by_map=20
2026-12-03 14:06:11 UTC  CROP  P04 P04_c01.jpg scan_box=1164,195,1313,259 size=700x301
2026-12-03 14:06:12 UTC  CROP  P05 P05_c01.jpg scan_box=671,265,835,361 size=700x410
2026-12-03 14:06:12 UTC  CROP  P06 P06_c01.jpg scan_box=1156,267,1297,362 size=700x472
2026-12-03 14:06:12 UTC  CROP  P07 P07_c01.jpg scan_box=1145,380,1254,442 size=700x398
2026-12-03 14:06:12 UTC  CROP  P08 P08_c01.jpg scan_box=1273,373,1363,440 size=700x521
2026-12-03 14:06:12 UTC  CROP  P09 P09_c01.jpg scan_box=1425,368,1492,428 size=700x627
2026-12-03 14:06:12 UTC  CROP  P10 P10_c01.jpg scan_box=1506,363,1630,433 size=700x395
2026-12-03 14:06:13 UTC  CROP  P11 P11_c01.jpg scan_box=352,463,473,535 size=700x417
2026-12-03 14:06:13 UTC  CROP  P13 P13_c01.jpg scan_box=1039,594,1156,674 size=700x479
2026-12-03 14:06:13 UTC  CROP  P14 P14_c01.jpg scan_box=1469,833,1601,938 size=700x557
2026-12-03 14:06:13 UTC  CROP  P15 P15_c01.jpg scan_box=465,1264,652,1349 size=700x318
2026-12-03 14:06:13 UTC  CROP  P16 P16_c01.jpg scan_box=789,1876,1117,1967 size=700x194
2026-12-03 14:06:13 UTC  CROP  P17 P17_c01.jpg scan_box=1148,2010,1236,2069 size=700x469
2026-12-03 14:06:14 UTC  CROP  P18 P18_c01.jpg scan_box=1312,1990,1403,2062 size=700x554
2026-12-03 14:06:14 UTC  CROP  P19 P19_c01.jpg scan_box=1435,1993,1655,2075 size=700x261
2026-12-03 14:06:14 UTC  CROP  P20 P20_c01.jpg scan_box=1067,2061,1181,2120 size=700x362
2026-12-03 14:06:59 UTC  CROP  P07 P07_c02.jpg scan_box=1331,261,1667,346 size=700x177
2026-12-03 14:06:59 UTC  CROP  P14 P14_c02.jpg scan_box=910,1120,1091,1187 size=700x259
2026-12-03 14:06:59 UTC  CROP  P15 P15_c02.jpg scan_box=1343,1561,1580,1630 size=700x204
2026-12-03 14:06:59 UTC  CROP  P19 P19_c02.jpg scan_box=866,2056,967,2120 size=700x444
2026-12-03 14:08:18 UTC  READINGS  places=16 letters=32 seen_sha256=07bb3f8f9fc50286b49dbefa14b00d72c92989a816322e199e3d9ea7f03833d1
2026-12-03 14:10:01 UTC  CROP  P14 P14_c03.jpg scan_box=850,786,914,844 size=700x634
2026-12-03 14:10:01 UTC  CROP  P16 P16_c02.jpg scan_box=375,1943,565,2048 size=700x387
2026-12-03 14:13:03 UTC  APPLY  places=16 changed=7 page_sha256=327f997780b449b74a7532bc48cc095eb903b2ddc27394a2a2129893999bafdc answers_sha256=73a384a6d79dc9033db1cfc3a6f6afc315e20f9dc7af6269a0d92e952a5814ad unknown_commands=0
2026-12-03 14:13:03 UTC  DONE  all conditions hold
```
