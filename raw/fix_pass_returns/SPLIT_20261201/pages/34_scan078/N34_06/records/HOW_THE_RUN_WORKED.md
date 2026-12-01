# How the run worked: N34_06_34_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_06_34_078

Page: cote 34, scan 78. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:58:41 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=15
2026-12-01 17:59:36 UTC  CROP  P01 P01_c01.jpg scan_box=881,17,1109,69 size=700x160
2026-12-01 17:59:36 UTC  CROP  P01 P01_c02.jpg scan_box=1176,17,1624,91 size=700x116
2026-12-01 17:59:36 UTC  CROP  P05 P05_c01.jpg scan_box=937,129,1199,200 size=700x190
2026-12-01 17:59:36 UTC  CROP  P11 P11_c01.jpg scan_box=882,403,1073,468 size=700x238
2026-12-01 17:59:37 UTC  CROP  P12 P12_c01.jpg scan_box=1121,405,1264,467 size=700x303
2026-12-01 17:59:37 UTC  CROP  P14 P14_c01.jpg scan_box=796,473,894,557 size=700x600
2026-12-01 17:59:37 UTC  CROP  P17 P17_c01.jpg scan_box=715,1109,892,1221 size=700x443
2026-12-01 17:59:38 UTC  CROP  P18 P18_c01.jpg scan_box=288,1244,545,1324 size=700x218
2026-12-01 17:59:38 UTC  CROP  P23 P23_c01.jpg scan_box=526,1490,883,1603 size=700x222
2026-12-01 17:59:38 UTC  CROP  P25 P25_c01.jpg scan_box=1261,1476,1527,1569 size=700x245
2026-12-01 17:59:39 UTC  CROP  P27 P27_c01.jpg scan_box=1247,1541,1543,1609 size=700x161
2026-12-01 17:59:39 UTC  CROP  P28 P28_c01.jpg scan_box=98,1700,719,1818 size=700x133 on=page.jpg
2026-12-01 17:59:39 UTC  CROP  P29 P29_c01.jpg scan_box=912,1814,1219,1906 size=700x210
2026-12-01 17:59:40 UTC  CROP  P38 P38_c01.jpg scan_box=1385,1982,1588,2082 size=700x345
2026-12-01 18:00:27 UTC  CROP  P23 P23_c02.jpg scan_box=739,1494,822,1552 size=700x489
2026-12-01 18:00:54 UTC  READINGS  places=13 letters=26 seen_sha256=e99d262f390035deb9d2ea33a386eb9cb5ba47b814a7a81604699bda00cf5fb6
2026-12-01 18:03:42 UTC  APPLY  places=13 changed=5 page_sha256=5eacdbe136a1b0c1872503c3405c72630e142b43f03c39a3f0345a3e871d73f2 answers_sha256=0bbe667578083a7560ab1f990e7ce1c323a56db871b7f37c87168ff20a2030b3 unknown_commands=0
2026-12-01 18:03:42 UTC  DONE  all conditions hold
2026-12-01 18:11:18 UTC  DONE  all conditions hold
```
