# How the run worked: Q157x2_36_157-2_178

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_36_157-2_178

Page: cote 157-2, scan 178. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:52 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=21
2026-12-03 15:25:15 UTC  CROP  P01 P01_c01.jpg scan_box=1033,94,1265,188 size=700x284
2026-12-03 15:25:15 UTC  CROP  P02 P02_c01.jpg scan_box=658,188,890,277 size=700x269
2026-12-03 15:25:15 UTC  CROP  P04 P04_c01.jpg scan_box=1294,295,1425,394 size=700x529
2026-12-03 15:25:16 UTC  CROP  P07 P07_c01.jpg scan_box=1184,570,1602,639 size=700x116
2026-12-03 15:25:16 UTC  CROP  P09 P09_c01.jpg scan_box=251,786,457,859 size=700x248
2026-12-03 15:25:16 UTC  CROP  P17 P17_c01.jpg scan_box=236,1628,506,1703 size=700x194
2026-12-03 15:25:17 UTC  CROP  P18 P18_c01.jpg scan_box=259,1786,455,1855 size=700x246
2026-12-03 15:25:17 UTC  CROP  P21 P21_c01.jpg scan_box=251,2262,423,2342 size=700x326
2026-12-03 15:25:17 UTC  CROP  P22 P22_c01.jpg scan_box=57,267,330,504 size=700x608 on=G01
2026-12-03 15:25:18 UTC  CROP  P23 P23_c01.jpg scan_box=11,1671,463,2205 size=593x700 on=page.jpg
2026-12-03 15:25:18 UTC  CROP  P23 P23_c02.jpg scan_box=27,1746,898,2361 size=700x494 on=page.jpg
2026-12-03 15:27:15 UTC  READINGS  places=10 letters=10 seen_sha256=a431a87cb65036b5fdfd71ca7f929acf32939afcce9dfc0daf8f39fad78bfa3d
2026-12-03 15:28:43 UTC  CROP  P07 P07_c02.jpg scan_box=742,576,1260,655 size=700x107 on=G02
2026-12-03 15:28:43 UTC  CROP  X01 X01_c01.jpg scan_box=857,2081,1036,2176 size=700x372 on=G05
2026-12-03 15:31:40 UTC  APPLY  places=10 changed=8 page_sha256=d63536daf3f35a7411d995fcb13c29edfd2f6e83922f1e2a4ee12ef0deffdd0a answers_sha256=362f43feb8d97dd0686dcb8448dc519163486b47683a7e24585fc2ce2579ad13 unknown_commands=0
2026-12-03 15:31:40 UTC  DONE  all conditions hold
```
