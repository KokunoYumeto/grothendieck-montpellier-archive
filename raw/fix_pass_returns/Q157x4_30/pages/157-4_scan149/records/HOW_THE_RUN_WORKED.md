# How the run worked: Q157x4_30_157-4_149

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_30_157-4_149

Page: cote 157-4, scan 149. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:28 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=33
2026-12-03 15:36:31 UTC  CROP  P05 P05_c01.jpg scan_box=242,340,548,457 size=700x268
2026-12-03 15:36:32 UTC  CROP  P06 P06_c01.jpg scan_box=731,320,1029,405 size=700x200
2026-12-03 15:36:32 UTC  CROP  P09 P09_c01.jpg scan_box=691,499,776,585 size=692x700
2026-12-03 15:36:33 UTC  CROP  P12 P12_c01.jpg scan_box=450,740,879,880 size=700x228
2026-12-03 15:36:34 UTC  CROP  P12 P12_c02.jpg scan_box=1076,717,1575,833 size=700x163
2026-12-03 15:36:35 UTC  CROP  P17 P17_c01.jpg scan_box=1163,1135,1635,1244 size=700x162
2026-12-03 15:36:35 UTC  CROP  P18 P18_c01.jpg scan_box=392,1378,498,1481 size=700x680
2026-12-03 15:36:36 UTC  CROP  P23 P23_c01.jpg scan_box=447,1613,864,1732 size=700x200
2026-12-03 15:36:36 UTC  CROP  P25 P25_c01.jpg scan_box=850,1811,978,1872 size=700x334
2026-12-03 15:36:36 UTC  CROP  P27 P27_c01.jpg scan_box=515,1879,1026,1988 size=700x149
2026-12-03 15:36:37 UTC  CROP  P30 P30_c01.jpg scan_box=291,2115,692,2219 size=700x182
2026-12-03 15:36:38 UTC  CROP  P32 P32_c01.jpg scan_box=1182,2072,1473,2178 size=700x255
2026-12-03 15:36:38 UTC  CROP  P33 P33_c01.jpg scan_box=517,2184,904,2303 size=700x215
2026-12-03 15:36:39 UTC  CROP  P33 P33_c02.jpg scan_box=919,2156,1123,2255 size=700x340
2026-12-03 15:38:33 UTC  READINGS  places=12 letters=12 seen_sha256=7d4b7f7e5166841f80e4c2f6cd1a1ae2a70de4e39a0f701b171aae4ab9890780
2026-12-03 15:40:05 UTC  CROP  X01 X01_c01.jpg scan_box=1267,121,1352,182 size=700x502 on=G01
2026-12-03 15:40:06 UTC  CROP  X02 X02_c01.jpg scan_box=958,2051,1060,2141 size=700x618 on=G04
2026-12-03 15:41:33 UTC  APPLY  places=12 changed=11 page_sha256=4aa7aa0335af074805938a0f0427344b271a853a54a9cf01db75304064f6f7b7 answers_sha256=6463a4fc6570b74d3d707fad60e0f0b7f3c6d4f0297f23267b131769b80f0d34 unknown_commands=0
2026-12-03 15:41:33 UTC  DONE  all conditions hold
2026-12-03 16:06:56 UTC  DONE  all conditions hold
```
