# How the run worked: Q25_11_25_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_11_25_049

Page: cote 25, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: X06 (none (G04 x0.98)), X07 (none (G07 x1.00)).

## The log

```
2026-12-03 15:49:36 UTC  PLACES  places=9 pictures=8 his=0 placed_by_map=38
2026-12-03 15:51:06 UTC  CROP  P01 P01_c01.jpg scan_box=1571,7,1657,82 size=700x610
2026-12-03 15:51:07 UTC  CROP  P08 P08_c01.jpg scan_box=205,301,504,352 size=700x119
2026-12-03 15:51:07 UTC  CROP  P12 P12_c01.jpg scan_box=779,446,1425,487 size=700x44 on=G03
2026-12-03 15:51:07 UTC  CROP  P13 P13_c01.jpg scan_box=184,516,575,581 size=700x116
2026-12-03 15:51:07 UTC  CROP  P28 P28_c01.jpg scan_box=1157,1188,1233,1286 size=543x700
2026-12-03 15:51:08 UTC  CROP  P34 P34_c01.jpg scan_box=1380,1766,1429,1837 size=483x700
2026-12-03 15:51:08 UTC  CROP  P38 P38_c01.jpg scan_box=488,1957,643,2030 size=700x330
2026-12-03 15:51:08 UTC  CROP  P39 P39_c01.jpg scan_box=29,959,249,1132 size=700x550 on=G04
2026-12-03 15:51:08 UTC  CROP  P41 P41_c01.jpg scan_box=22,2054,137,2146 size=700x560
2026-12-03 15:51:09 UTC  CROP  X01 X01_c01.jpg scan_box=625,34,756,83 size=700x262 on=G01
2026-12-03 15:51:09 UTC  CROP  X02 X02_c01.jpg scan_box=688,358,1071,422 size=700x117 on=G02
2026-12-03 15:52:16 UTC  READINGS  places=9 letters=9 seen_sha256=042445d85011799399633e19d9b15afcbe074ff52d02830a884def902a557b84
2026-12-03 15:54:25 UTC  CROP  X03 X03_c01.jpg scan_box=1170,1187,1239,1286 size=488x700 on=G05
2026-12-03 15:54:25 UTC  CROP  X04 X04_c01.jpg scan_box=1025,928,1244,1006 size=700x249 on=G04
2026-12-03 15:54:25 UTC  CROP  X05 X05_c01.jpg scan_box=1056,951,1284,1041 size=700x276 on=G04
2026-12-03 15:57:08 UTC  APPLY  places=9 changed=15 page_sha256=2ee12437245115e1a7164de6313b2982d8e29a86649390bdb9648edb3c5e236d answers_sha256=13f874a9d0b252727d3b06724646187a6c35fff35359684c6ee746fe63e7741f unknown_commands=0
2026-12-03 15:57:08 UTC  DONE  all conditions hold
```
