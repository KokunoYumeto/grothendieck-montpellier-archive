# How the run worked: Q157x5_58_157-5_291

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_58_157-5_291

Page: cote 157-5, scan 291. Written by tools/done.py from out/progress.log, 2026-12-03 15:30:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: P04 (none (G01 x1.00)), P26 (none (G04 x0.71)).

## The log

```
2026-12-03 15:22:31 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=27
2026-12-03 15:23:56 UTC  CROP  P01 P01_c01.jpg scan_box=648,26,778,114 size=700x474
2026-12-03 15:23:57 UTC  CROP  P02 P02_c01.jpg scan_box=1188,97,1304,188 size=700x549
2026-12-03 15:23:57 UTC  CROP  P03 P03_c01.jpg scan_box=718,180,877,248 size=700x299
2026-12-03 15:23:57 UTC  CROP  P03 P03_c02.jpg scan_box=1535,170,1647,240 size=700x438
2026-12-03 15:23:57 UTC  CROP  P05 P05_c01.jpg scan_box=939,301,1219,401 size=700x250
2026-12-03 15:23:58 UTC  CROP  P07 P07_c01.jpg scan_box=1524,286,1614,378 size=685x700
2026-12-03 15:23:58 UTC  CROP  P09 P09_c01.jpg scan_box=1474,438,1654,542 size=700x404
2026-12-03 15:23:58 UTC  CROP  P18 P18_c01.jpg scan_box=362,1322,766,1437 size=700x199
2026-12-03 15:23:58 UTC  CROP  P18 P18_c02.jpg scan_box=759,1295,1252,1409 size=700x162
2026-12-03 15:23:59 UTC  CROP  P20 P20_c01.jpg scan_box=1408,1276,1475,1361 size=552x700
2026-12-03 15:23:59 UTC  CROP  P22 P22_c01.jpg scan_box=1027,1647,1175,1785 size=700x653
2026-12-03 15:24:00 UTC  CROP  P27 P27_c01.jpg scan_box=440,2119,796,2335 size=700x425
2026-12-03 15:24:00 UTC  CROP  P27 P27_c02.jpg scan_box=771,2111,1064,2239 size=700x306
2026-12-03 15:24:01 UTC  CROP  P28 P28_c01.jpg scan_box=1,1135,408,1529 size=700x678 on=G03
2026-12-03 15:24:01 UTC  CROP  P28 P28_c02.jpg scan_box=313,754,625,1096 size=639x700 on=G02
2026-12-03 15:24:01 UTC  CROP  P28 P28_c03.jpg scan_box=588,524,879,851 size=623x700 on=G02
2026-12-03 15:26:31 UTC  READINGS  places=13 letters=13 seen_sha256=8b0cef3f28d454c47c53d8ac9248bcf3bb2d596e13b0d49540e728f08beb0a8b
2026-12-03 15:30:27 UTC  APPLY  places=13 changed=10 page_sha256=6d3832c26061c33d86124596c82d95cacc0060ae48c552924b65890a0449c6a8 answers_sha256=07c200fd7d80e898d5c47d479977c907f939493a7e692b4ba4a1f1001c466490 unknown_commands=0
2026-12-03 15:30:27 UTC  DONE  all conditions hold
```
