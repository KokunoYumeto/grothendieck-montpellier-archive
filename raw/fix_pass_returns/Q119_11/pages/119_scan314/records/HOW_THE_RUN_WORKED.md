# How the run worked: Q119_11_119_314

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_11_119_314

Page: cote 119, scan 314. Written by tools/done.py from out/progress.log, 2026-12-03 08:20:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:14:02 UTC  PLACES  places=10 pictures=1 his=0 placed_by_map=10
2026-12-03 08:15:37 UTC  CROP  P02 P02_c01.jpg scan_box=875,1541,1027,1583 size=700x193
2026-12-03 08:15:37 UTC  CROP  P03 P03_c01.jpg scan_box=1168,1589,1411,1649 size=700x173
2026-12-03 08:15:37 UTC  CROP  P04 P04_c01.jpg scan_box=1418,1592,1578,1645 size=700x232
2026-12-03 08:15:37 UTC  CROP  P06 P06_c01.jpg scan_box=727,1648,879,1718 size=700x322
2026-12-03 08:15:38 UTC  CROP  P07 P07_c01.jpg scan_box=905,1649,1396,1718 size=700x98
2026-12-03 08:15:38 UTC  CROP  P09 P09_c01.jpg scan_box=1466,1660,1629,1721 size=700x262
2026-12-03 08:15:38 UTC  CROP  X01 X01_c01.jpg scan_box=19,2257,132,2345 size=700x545 on=page.jpg
2026-12-03 08:16:26 UTC  READINGS  places=10 letters=19 seen_sha256=6a58545518375dc490aec20efcf7b4ec0738facc8a8331c7281f80b2a0ffad6b
2026-12-03 08:17:29 UTC  CROP  X01 X01_c02.jpg scan_box=642,622,811,674 size=700x215 on=page.jpg
2026-12-03 08:17:30 UTC  CROP  X02 X02_c01.jpg scan_box=658,685,827,742 size=700x236 on=page.jpg
2026-12-03 08:17:30 UTC  CROP  X03 X03_c01.jpg scan_box=527,937,1150,1025 size=700x99 on=page.jpg
2026-12-03 08:17:30 UTC  CROP  X04 X04_c01.jpg scan_box=882,1040,1421,1101 size=700x79 on=page.jpg
2026-12-03 08:19:51 UTC  APPLY  places=10 changed=3 page_sha256=a59265e5bed4146baa3dbde2b7c0e030f753af2bbc0cbf40560f9428633e07f8 answers_sha256=e4a464c5a87b9bf5fa1efa2a96ce5c64cbd71d43a8767a667c6a0d9e92def7cc unknown_commands=0
2026-12-03 08:19:51 UTC  DONE  all conditions hold
2026-12-03 08:20:19 UTC  DONE  all conditions hold
```
