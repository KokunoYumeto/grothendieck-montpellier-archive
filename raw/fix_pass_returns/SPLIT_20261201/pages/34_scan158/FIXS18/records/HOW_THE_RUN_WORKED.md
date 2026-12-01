# How the run worked: FIXS18_34_158

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS18_34_158

Page: cote 34, scan 158. Written by tools/done.py from out/progress.log, 2026-12-01 15:11:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:08:43 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=25
2026-12-01 15:09:10 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=6
2026-12-01 15:09:58 UTC  CROP  P01 P01_c01.jpg scan_box=781,22,1299,100 size=700x105
2026-12-01 15:09:59 UTC  CROP  P01 P01_c02.jpg scan_box=1175,27,1277,66 size=700x268
2026-12-01 15:09:59 UTC  CROP  P02 P02_c01.jpg scan_box=833,104,1045,185 size=700x267
2026-12-01 15:09:59 UTC  CROP  P07 P07_c01.jpg scan_box=981,888,1356,964 size=700x142
2026-12-01 15:09:59 UTC  CROP  P11 P11_c01.jpg scan_box=1437,1035,1657,1109 size=700x235
2026-12-01 15:09:59 UTC  CROP  P15 P15_c01.jpg scan_box=1066,1463,1399,1533 size=700x147
2026-12-01 15:09:59 UTC  CROP  P16 P16_c01.jpg scan_box=630,1528,1171,1582 size=700x70
2026-12-01 15:10:20 UTC  READINGS  places=6 letters=12 seen_sha256=ef7fb3f9372dae565c4323e9c5573c7c70feb628a15da6a03649ba263ca339b2
2026-12-01 15:11:14 UTC  CROP  P11 P11_c02.jpg scan_box=1408,1036,1683,1120 size=700x214 on=page.jpg
2026-12-01 15:11:14 UTC  CROP  P15 P15_c02.jpg scan_box=1065,1474,1259,1529 size=700x198
2026-12-01 15:11:14 UTC  CROP  P16 P16_c02.jpg scan_box=834,1513,1015,1573 size=700x232
2026-12-01 15:11:38 UTC  APPLY  places=6 changed=3 page_sha256=22fcf44ef25b8b349e2e16f7bc0ea1aae19a690a160fa2864299a3587a69936a answers_sha256=f63645663d3b7eb0269fa9828f557ce329912bfd25418db814668465da6ec268 unknown_commands=0
2026-12-01 15:11:39 UTC  DONE  all conditions hold
```
