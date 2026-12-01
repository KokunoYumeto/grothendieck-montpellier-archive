# How the run worked: N34_19_34_198

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_19_34_198

Page: cote 34, scan 198. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:46:10 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=11
2026-12-01 17:46:52 UTC  CROP  P01 P01_c01.jpg scan_box=1364,22,1499,79 size=700x296
2026-12-01 17:46:53 UTC  CROP  P01 P01_c02.jpg scan_box=1518,25,1628,84 size=700x375
2026-12-01 17:46:53 UTC  CROP  P03 P03_c01.jpg scan_box=291,402,436,476 size=700x357
2026-12-01 17:46:53 UTC  CROP  P03 P03_c02.jpg scan_box=1038,385,1542,531 size=700x203
2026-12-01 17:46:54 UTC  CROP  P04 P04_c01.jpg scan_box=361,710,586,770 size=700x187
2026-12-01 17:46:54 UTC  CROP  P05 P05_c01.jpg scan_box=766,708,907,773 size=700x323
2026-12-01 17:46:54 UTC  CROP  P07 P07_c01.jpg scan_box=653,776,851,844 size=700x240
2026-12-01 17:46:55 UTC  CROP  P09 P09_c01.jpg scan_box=1480,1065,1571,1117 size=700x400
2026-12-01 17:46:55 UTC  CROP  P14 P14_c01.jpg scan_box=502,1773,575,1826 size=700x508
2026-12-01 17:46:55 UTC  CROP  P16 P16_c01.jpg scan_box=932,1719,1137,1810 size=700x311
2026-12-01 17:46:55 UTC  CROP  P17 P17_c01.jpg scan_box=1180,1721,1271,1821 size=637x700
2026-12-01 17:46:56 UTC  CROP  P18 P18_c01.jpg scan_box=1295,1699,1363,1815 size=410x700
2026-12-01 17:47:29 UTC  READINGS  places=10 letters=18 seen_sha256=77949c03fa56bebcaeb4d61cc3c8db4a18ebac0519b89a83997534027fbbde42
2026-12-01 17:48:01 UTC  CROP  P17 P17_c02.jpg scan_box=1218,1726,1265,1780 size=609x700
2026-12-01 17:48:40 UTC  APPLY  places=10 changed=9 page_sha256=9986d902ebd1053c6e5f041081ec3013fe92f8cebcfb2e7d29d4f6a92db8bcf7 answers_sha256=f871d164ec2e6be750d7257166e2b1e89271aa271e0f14cf4f51997966b02ee4 unknown_commands=0
2026-12-01 17:48:42 UTC  DONE  all conditions hold
2026-12-01 18:03:09 UTC  APPLY  places=10 changed=9 page_sha256=9986d902ebd1053c6e5f041081ec3013fe92f8cebcfb2e7d29d4f6a92db8bcf7 answers_sha256=25453ddf018558468a110a6c13198d21020890b6e3914ace07fbba4d4d98a4ce unknown_commands=0
2026-12-01 18:03:09 UTC  DONE  all conditions hold
2026-12-01 18:26:44 UTC  DONE  all conditions hold
```
