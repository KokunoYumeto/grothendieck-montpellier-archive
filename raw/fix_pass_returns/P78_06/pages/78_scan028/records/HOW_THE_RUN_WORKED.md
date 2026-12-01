# How the run worked: P78_06_78_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_06_78_028

Page: cote 78, scan 28. Written by tools/done.py from out/progress.log, 2026-12-01 18:39:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:35:43 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=14
2026-12-01 18:36:33 UTC  CROP  P01 P01_c01.jpg scan_box=1102,134,1392,213 size=700x191
2026-12-01 18:36:35 UTC  CROP  P01 P01_c02.jpg scan_box=1287,187,1591,286 size=700x228
2026-12-01 18:36:38 UTC  CROP  P02 P02_c01.jpg scan_box=1188,295,1345,399 size=700x464
2026-12-01 18:36:40 UTC  CROP  P03 P03_c01.jpg scan_box=277,721,371,800 size=700x588
2026-12-01 18:36:42 UTC  CROP  P04 P04_c01.jpg scan_box=1102,794,1331,907 size=700x345
2026-12-01 18:36:44 UTC  CROP  P05 P05_c01.jpg scan_box=1396,893,1642,966 size=700x208
2026-12-01 18:36:48 UTC  CROP  P06 P06_c01.jpg scan_box=300,1128,553,1244 size=700x321
2026-12-01 18:36:50 UTC  CROP  P07 P07_c01.jpg scan_box=833,1228,1044,1315 size=700x289
2026-12-01 18:36:53 UTC  CROP  P08 P08_c01.jpg scan_box=1073,1340,1351,1435 size=700x239
2026-12-01 18:36:57 UTC  CROP  P09 P09_c01.jpg scan_box=657,1418,982,1567 size=700x321
2026-12-01 18:37:00 UTC  CROP  P11 P11_c01.jpg scan_box=794,1966,977,2048 size=700x314
2026-12-01 18:37:04 UTC  CROP  P13 P13_c01.jpg scan_box=365,2282,660,2338 size=700x133
2026-12-01 18:37:13 UTC  CROP  P14 P14_c01.jpg scan_box=1473,2275,1650,2341 size=700x261
2026-12-01 18:37:40 UTC  CROP  P01 P01_c03.jpg scan_box=594,442,945,586 size=700x287 on=page.jpg
2026-12-01 18:37:41 UTC  CROP  P03 P03_c02.jpg scan_box=263,800,599,1028 size=700x475
2026-12-01 18:37:58 UTC  READINGS  places=12 letters=24 seen_sha256=a6df46918f22eb33986d0e240de7561df77fb871dbf1ef389a498fb0624498df
2026-12-01 18:39:23 UTC  APPLY  places=12 changed=5 page_sha256=9be262b54484170cee7c2e0341c3ff989a61b86c2c64b4fd31af2e6b46e2d026 answers_sha256=1ddc20f7cede182aee6610f0e24ad103dec08490ba1adadefc2ddd849928b781 unknown_commands=0
2026-12-01 18:39:23 UTC  DONE  all conditions hold
```
