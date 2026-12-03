# How the run worked: Q157x4_12_157-4_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_12_157-4_061

Page: cote 157-4, scan 61. Written by tools/done.py from out/progress.log, 2026-12-03 16:21:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:07 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=18
2026-12-03 16:10:12 UTC  CROP  P02 P02_c01.jpg scan_box=490,314,604,383 size=700x424
2026-12-03 16:10:12 UTC  CROP  P06 P06_c01.jpg scan_box=448,482,820,598 size=700x218
2026-12-03 16:10:12 UTC  CROP  P07 P07_c01.jpg scan_box=188,994,392,1084 size=700x309
2026-12-03 16:10:12 UTC  CROP  P08 P08_c01.jpg scan_box=1472,1167,1598,1302 size=653x700
2026-12-03 16:10:13 UTC  CROP  P12 P12_c01.jpg scan_box=1078,1375,1299,1515 size=700x443
2026-12-03 16:10:13 UTC  CROP  P13 P13_c01.jpg scan_box=202,1574,378,1688 size=700x453
2026-12-03 16:10:13 UTC  CROP  P15 P15_c01.jpg scan_box=118,1753,479,1867 size=700x221 on=G04
2026-12-03 16:10:13 UTC  CROP  P18 P18_c01.jpg scan_box=722,2214,1001,2308 size=700x236
2026-12-03 16:10:13 UTC  CROP  P01 P01_c01.jpg scan_box=1260,184,1358,253 size=700x493 on=G01
2026-12-03 16:11:04 UTC  CROP  P16 P16_c01.jpg scan_box=122,1869,671,2023 size=700x196 on=G04
2026-12-03 16:11:04 UTC  CROP  P17 P17_c01.jpg scan_box=106,2128,490,2290 size=700x295
2026-12-03 16:11:04 UTC  CROP  P19 P19_c01.jpg scan_box=7,1887,451,2282 size=700x623 on=page.jpg
2026-12-03 16:11:04 UTC  CROP  P19 P19_c02.jpg scan_box=335,1643,831,2111 size=700x660 on=page.jpg
2026-12-03 16:12:41 UTC  READINGS  places=11 letters=11 seen_sha256=003abde1a10fd31ebc8e08a2bca9cb5b3a9769369e222dad20f439954888dfc9
2026-12-03 16:14:05 UTC  CROP  X01 X01_c01.jpg scan_box=544,1291,726,1367 size=700x292 on=G03
2026-12-03 16:20:08 UTC  APPLY  places=11 changed=9 page_sha256=c209ab7aac921ce8c7dab03c63fb577674298a092e580a94b1d64cae9ff74684 answers_sha256=73913617dda10a4f2bd39d0ba95de1b00c41bda2b6a4f0e238af7fc092492ee5 unknown_commands=0
2026-12-03 16:20:08 UTC  DONE  all conditions hold
2026-12-03 16:21:51 UTC  DONE  all conditions hold
```
