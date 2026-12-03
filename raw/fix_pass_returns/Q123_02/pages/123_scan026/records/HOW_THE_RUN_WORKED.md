# How the run worked: Q123_02_123_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_02_123_026

Page: cote 123, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 19:23:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:15:28 UTC  PLACES  places=9 pictures=2 his=4 placed_by_map=7
2026-12-03 19:16:34 UTC  CROP  P01 P01_c01.jpg scan_box=171,30,856,415 size=700x393
2026-12-03 19:16:34 UTC  CROP  P01 P01_c02.jpg scan_box=857,26,1548,519 size=700x499
2026-12-03 19:16:35 UTC  CROP  P01 P01_c03.jpg scan_box=194,610,1002,981 size=700x321
2026-12-03 19:16:35 UTC  CROP  P01 P01_c04.jpg scan_box=192,965,1012,1193 size=700x195
2026-12-03 19:16:35 UTC  CROP  P03 P03_c01.jpg scan_box=252,1565,395,1622 size=700x279
2026-12-03 19:16:35 UTC  CROP  P04 P04_c01.jpg scan_box=443,1604,586,1657 size=700x259
2026-12-03 19:16:35 UTC  CROP  P05 P05_c01.jpg scan_box=1176,1588,1277,1638 size=700x347
2026-12-03 19:16:35 UTC  CROP  P06 P06_c01.jpg scan_box=1348,1581,1421,1643 size=700x595
2026-12-03 19:16:35 UTC  CROP  P07 P07_c01.jpg scan_box=1419,1585,1624,1643 size=700x198
2026-12-03 19:16:36 UTC  CROP  P09 P09_c01.jpg scan_box=6,295,158,498 size=524x700 on=G01
2026-12-03 19:16:36 UTC  CROP  P10 P10_c01.jpg scan_box=45,481,143,562 size=700x579 on=G01
2026-12-03 19:17:41 UTC  READINGS  places=9 letters=18 seen_sha256=8c23288a9bddf7add1352632c1c0b4e4ead25fb66597e307b4ea90c4778302c1
2026-12-03 19:22:34 UTC  APPLY  places=9 changed=3 page_sha256=a5ca3d0c9530b66480eaa70e153504dd87447155a9eb311a87847e2204542447 answers_sha256=a3bf5e774091953e92c57dbd07d2129d149d621e1bd93657dfdea35f2b40f425 unknown_commands=0
2026-12-03 19:22:34 UTC  DONE  all conditions hold
2026-12-03 19:23:06 UTC  DONE  all conditions hold
```
