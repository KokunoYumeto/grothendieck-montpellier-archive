# How the run worked: Q157x3_27_157-3_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_27_157-3_132

Page: cote 157-3, scan 132. Written by tools/done.py from out/progress.log, 2026-12-03 18:12:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:08:16 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=23
2026-12-03 18:09:13 UTC  CROP  P01 P01_c01.jpg scan_box=815,70,1000,171 size=700x382
2026-12-03 18:09:13 UTC  CROP  P03 P03_c01.jpg scan_box=434,389,657,465 size=700x239
2026-12-03 18:09:14 UTC  CROP  P04 P04_c01.jpg scan_box=781,382,1043,449 size=700x179
2026-12-03 18:09:14 UTC  CROP  P05 P05_c01.jpg scan_box=1299,444,1603,509 size=700x150
2026-12-03 18:09:14 UTC  CROP  P10 P10_c01.jpg scan_box=816,1033,992,1110 size=700x306
2026-12-03 18:09:14 UTC  CROP  P12 P12_c01.jpg scan_box=405,1224,513,1285 size=700x395
2026-12-03 18:09:14 UTC  CROP  P15 P15_c01.jpg scan_box=705,1461,808,1545 size=700x571
2026-12-03 18:09:14 UTC  CROP  P16 P16_c01.jpg scan_box=1445,1440,1589,1519 size=700x384
2026-12-03 18:09:15 UTC  CROP  P17 P17_c01.jpg scan_box=276,1562,351,1644 size=640x700
2026-12-03 18:09:15 UTC  CROP  P24 P24_c01.jpg scan_box=16,1141,347,1590 size=516x700 on=G04
2026-12-03 18:10:14 UTC  READINGS  places=10 letters=10 seen_sha256=6f7663698cef6bcebde63af8d70351219788250910ffdcf03187dafb568e351d
2026-12-03 18:10:45 UTC  CROP  P01 P01_c02.jpg scan_box=531,90,823,191 size=700x242
2026-12-03 18:10:46 UTC  CROP  P24 P24_c02.jpg scan_box=0,1131,405,1609 size=593x700 on=G04
2026-12-03 18:12:21 UTC  APPLY  places=10 changed=8 page_sha256=dbd4a03963feed82190fe18af56eddbbbe21f29f47421e63c7e316639d15bfbf answers_sha256=a8fab3bb288e0e15183113f9dee136d20c941e9b1e14237796f28165cd4e1ff7 unknown_commands=0
2026-12-03 18:12:21 UTC  DONE  all conditions hold
```
