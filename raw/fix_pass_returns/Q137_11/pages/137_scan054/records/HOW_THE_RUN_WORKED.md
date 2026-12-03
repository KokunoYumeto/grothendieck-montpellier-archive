# How the run worked: Q137_11_137_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_11_137_054

Page: cote 137, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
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
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: X03 (none (G05 x1.00)).

## The log

```
2026-12-03 14:32:08 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=14
2026-12-03 14:33:27 UTC  CROP  P02 P02_c01.jpg scan_box=883,218,1071,294 size=700x283
2026-12-03 14:33:27 UTC  CROP  P03 P03_c01.jpg scan_box=1044,220,1267,298 size=700x245
2026-12-03 14:33:27 UTC  CROP  P04 P04_c01.jpg scan_box=513,374,864,483 size=700x217
2026-12-03 14:33:28 UTC  CROP  P04 P04_c02.jpg scan_box=1159,468,1401,550 size=700x237 on=page.jpg
2026-12-03 14:33:28 UTC  CROP  P05 P05_c01.jpg scan_box=536,770,686,828 size=700x271
2026-12-03 14:33:28 UTC  CROP  P06 P06_c01.jpg scan_box=531,831,930,926 size=700x167
2026-12-03 14:33:28 UTC  CROP  P07 P07_c01.jpg scan_box=530,1003,804,1084 size=700x207
2026-12-03 14:33:28 UTC  CROP  P07 P07_c02.jpg scan_box=834,988,1170,1101 size=700x235
2026-12-03 14:33:28 UTC  CROP  P07 P07_c03.jpg scan_box=873,1093,1174,1231 size=700x321
2026-12-03 14:33:29 UTC  CROP  P08 P08_c01.jpg scan_box=899,1325,1140,1413 size=700x256
2026-12-03 14:33:29 UTC  CROP  P09 P09_c01.jpg scan_box=408,1453,560,1523 size=700x322
2026-12-03 14:33:29 UTC  CROP  P11 P11_c01.jpg scan_box=1046,1682,1373,1772 size=700x193
2026-12-03 14:33:29 UTC  CROP  P12 P12_c01.jpg scan_box=872,1780,1012,1846 size=700x330
2026-12-03 14:33:29 UTC  CROP  P13 P13_c01.jpg scan_box=311,1890,621,1979 size=700x201
2026-12-03 14:33:29 UTC  CROP  P14 P14_c01.jpg scan_box=737,1864,976,1951 size=700x255
2026-12-03 14:33:30 UTC  CROP  X01 X01_c01.jpg scan_box=1309,1595,1384,1667 size=700x672 on=G05
2026-12-03 14:35:40 UTC  CROP  P04 P04_c03.jpg scan_box=772,508,1211,594 size=700x137 on=page.jpg
2026-12-03 14:35:40 UTC  CROP  P07 P07_c04.jpg scan_box=982,935,1172,1202 size=498x700
2026-12-03 14:36:16 UTC  READINGS  places=12 letters=21 seen_sha256=7f61d7e0d86b697c572f0234f4ea93076f66329fd8a17a3cd40a8a9b42709114
2026-12-03 14:40:50 UTC  APPLY  places=12 changed=12 page_sha256=f620f7071315da4087954c0aaed3e364c6318434047a9da676f86e968e0099e0 answers_sha256=396b6cc9ef6ab92f0d0f69df2a2734dbfbeef528e6298b01127e4828c49793ab unknown_commands=0
2026-12-03 14:40:50 UTC  DONE  all conditions hold
2026-12-03 14:49:31 UTC  DONE  all conditions hold
```
