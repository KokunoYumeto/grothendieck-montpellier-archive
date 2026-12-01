# How the run worked: WT34A_34_119

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run WT34A_34_119

Page: cote 34, scan 119. Written by tools/done.py from out/progress.log, 2026-12-01 14:38:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:28:39 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=10
2026-12-01 14:29:11 UTC  CROP  P01 P01_c01.jpg scan_box=202,42,344,109 size=700x330
2026-12-01 14:29:12 UTC  CROP  P02 P02_c01.jpg scan_box=682,23,971,110 size=700x211
2026-12-01 14:29:12 UTC  CROP  P03 P03_c01.jpg scan_box=1111,44,1222,113 size=700x435
2026-12-01 14:29:12 UTC  CROP  P03 P03_c02.jpg scan_box=1237,47,1372,115 size=700x353
2026-12-01 14:29:13 UTC  CROP  P04 P04_c01.jpg scan_box=211,131,337,212 size=700x450
2026-12-01 14:29:13 UTC  CROP  P04 P04_c02.jpg scan_box=1036,121,1204,176 size=700x229
2026-12-01 14:29:13 UTC  CROP  P07 P07_c01.jpg scan_box=236,363,376,425 size=700x310
2026-12-01 14:29:13 UTC  CROP  P11 P11_c01.jpg scan_box=1187,598,1339,678 size=700x368
2026-12-01 14:29:13 UTC  CROP  P13 P13_c01.jpg scan_box=236,733,313,810 size=700x700
2026-12-01 14:29:14 UTC  CROP  P31 P31_c01.jpg scan_box=281,1596,513,1652 size=700x169
2026-12-01 14:29:14 UTC  CROP  P31 P31_c02.jpg scan_box=505,1581,737,1649 size=700x205
2026-12-01 14:29:14 UTC  CROP  P34 P34_c01.jpg scan_box=1051,1939,1163,2005 size=700x412
2026-12-01 14:29:14 UTC  CROP  P35 P35_c01.jpg scan_box=1328,1953,1410,2000 size=700x401
2026-12-01 14:29:42 UTC  READINGS  places=10 letters=16 seen_sha256=d5b66cdf7254630fcb3dff8979f2cb677ad8e42d13a6fad9bc58e5ff47efd783
2026-12-01 14:30:28 UTC  CROP  P04 P04_c03.jpg scan_box=636,121,774,184 size=700x320 on=G01
2026-12-01 14:30:28 UTC  CROP  P04 P04_c04.jpg scan_box=983,603,1099,686 size=700x501 on=G03
2026-12-01 14:30:28 UTC  CROP  P04 P04_c05.jpg scan_box=1413,600,1528,670 size=700x426 on=G03
2026-12-01 14:30:28 UTC  CROP  P35 P35_c02.jpg scan_box=1316,1946,1428,2020 size=700x462 on=G05
2026-12-01 14:30:29 UTC  CROP  P35 P35_c03.jpg scan_box=673,621,753,680 size=700x516 on=G03
2026-12-01 14:30:29 UTC  CROP  P31 P31_c03.jpg scan_box=289,1598,740,1660 size=700x96 on=G04
2026-12-01 14:31:02 UTC  APPLY  places=10 changed=3 page_sha256=5f812af6461d8912d5b5103500492a3d6c1ad284dc9ea4a30711e60681e1e373 answers_sha256=40ba702fa2d63b521ff775a561bf4f7c57b2a1812d7f66203b6c9b6d4b108689 unknown_commands=0
2026-12-01 14:31:03 UTC  DONE  all conditions hold
2026-12-01 14:36:28 UTC  DONE  all conditions hold
2026-12-01 14:38:41 UTC  READINGS  places=10 letters=16 seen_sha256=a727a43d70d97d96c5913b89e814d451cec3f1da45922b6334a9f3f330a841d6
2026-12-01 14:38:41 UTC  APPLY  places=10 changed=3 page_sha256=5f812af6461d8912d5b5103500492a3d6c1ad284dc9ea4a30711e60681e1e373 answers_sha256=40ba702fa2d63b521ff775a561bf4f7c57b2a1812d7f66203b6c9b6d4b108689 unknown_commands=0
2026-12-01 14:38:41 UTC  DONE  all conditions hold
2026-12-01 14:38:43 UTC  DONE  all conditions hold
```
