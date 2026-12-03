# How the run worked: Q157x2_72_157-2_360

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_72_157-2_360

Page: cote 157-2, scan 360. Written by tools/done.py from out/progress.log, 2026-12-03 16:50:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:32:00 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=22
2026-12-03 16:33:21 UTC  CROP  P01 P01_c01.jpg scan_box=450,159,597,220 size=700x290
2026-12-03 16:33:21 UTC  CROP  P02 P02_c01.jpg scan_box=1309,131,1644,206 size=700x157
2026-12-03 16:33:21 UTC  CROP  P03 P03_c01.jpg scan_box=650,421,758,527 size=700x687
2026-12-03 16:33:21 UTC  CROP  P07 P07_c01.jpg scan_box=595,964,927,1062 size=700x207
2026-12-03 16:33:22 UTC  CROP  P09 P09_c01.jpg scan_box=227,1134,534,1217 size=700x189
2026-12-03 16:33:22 UTC  CROP  P10 P10_c01.jpg scan_box=1256,1156,1328,1204 size=700x467
2026-12-03 16:33:22 UTC  CROP  P11 P11_c01.jpg scan_box=551,1246,657,1324 size=700x515
2026-12-03 16:33:22 UTC  CROP  P15 P15_c01.jpg scan_box=238,1608,764,1697 size=700x118
2026-12-03 16:33:22 UTC  CROP  P17 P17_c01.jpg scan_box=1060,1929,1211,1989 size=700x278
2026-12-03 16:33:22 UTC  CROP  P18 P18_c01.jpg scan_box=1394,1924,1479,1974 size=700x412
2026-12-03 16:33:23 UTC  CROP  P20 P20_c01.jpg scan_box=787,2021,967,2103 size=700x319
2026-12-03 16:33:23 UTC  CROP  P21 P21_c01.jpg scan_box=826,2092,1470,2173 size=700x88
2026-12-03 16:33:23 UTC  CROP  P22 P22_c01.jpg scan_box=550,2204,778,2276 size=700x221
2026-12-03 16:33:23 UTC  CROP  P23 P23_c01.jpg scan_box=183,817,506,977 size=700x347 on=page.jpg
2026-12-03 16:35:11 UTC  READINGS  places=14 letters=14 seen_sha256=963e6ec1fb9d18abf094cb0ce5527fc60f4da73ba976e8d350db36b6183c4b26
2026-12-03 16:36:27 UTC  CROP  P23 P23_c02.jpg scan_box=183,454,259,542 size=605x700 on=page.jpg
2026-12-03 16:36:27 UTC  CROP  P01 P01_c02.jpg scan_box=1373,67,1613,144 size=700x225
2026-12-03 16:38:20 UTC  APPLY  places=14 changed=10 page_sha256=3aa86fa184bd7cb7ac0739993a7f5df8a1296c1ca9935c74d003de751c923810 answers_sha256=664c6c44c1bfe2a85c38cd957c7d49750a45ec1ed78bf04396ac15a8edf7a28a unknown_commands=0
2026-12-03 16:38:20 UTC  DONE  all conditions hold
2026-12-03 16:50:05 UTC  DONE  all conditions hold
```
