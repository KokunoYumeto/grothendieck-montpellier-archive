# How the run worked: Q57_20_57_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_20_57_105

Page: cote 57, scan 105. Written by tools/done.py from out/progress.log, 2026-12-03 14:42:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:31:50 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=23
2026-12-03 14:33:04 UTC  CROP  P01 P01_c01.jpg scan_box=530,200,689,275 size=700x330
2026-12-03 14:33:04 UTC  CROP  P02 P02_c01.jpg scan_box=1158,201,1231,272 size=700x681
2026-12-03 14:33:04 UTC  CROP  P03 P03_c01.jpg scan_box=237,296,548,381 size=700x191
2026-12-03 14:33:05 UTC  CROP  P03 P03_c02.jpg scan_box=509,299,771,380 size=700x216
2026-12-03 14:33:05 UTC  CROP  P05 P05_c01.jpg scan_box=1093,297,1232,359 size=700x312
2026-12-03 14:33:05 UTC  CROP  P06 P06_c01.jpg scan_box=930,258,1343,322 size=700x108
2026-12-03 14:33:05 UTC  CROP  P07 P07_c01.jpg scan_box=918,448,1523,528 size=700x93
2026-12-03 14:33:05 UTC  CROP  P11 P11_c01.jpg scan_box=301,1129,444,1191 size=700x303
2026-12-03 14:33:05 UTC  CROP  P12 P12_c01.jpg scan_box=301,1219,587,1299 size=700x196
2026-12-03 14:33:06 UTC  CROP  P13 P13_c01.jpg scan_box=1234,1193,1495,1280 size=700x233
2026-12-03 14:33:06 UTC  CROP  P14 P14_c01.jpg scan_box=308,1334,439,1393 size=700x315
2026-12-03 14:33:06 UTC  CROP  P15 P15_c01.jpg scan_box=622,1306,720,1376 size=700x500
2026-12-03 14:33:06 UTC  CROP  P18 P18_c01.jpg scan_box=1430,1742,1608,1809 size=700x263
2026-12-03 14:33:06 UTC  CROP  P19 P19_c01.jpg scan_box=586,1841,726,1926 size=700x425
2026-12-03 14:33:06 UTC  CROP  P24 P24_c01.jpg scan_box=20,1320,327,1643 size=665x700 on=G05
2026-12-03 14:33:07 UTC  CROP  P25 P25_c01.jpg scan_box=28,1626,322,1995 size=558x700 on=G06
2026-12-03 14:34:57 UTC  CROP  P12 P12_c02.jpg scan_box=969,1104,1604,1170 size=700x73 on=G04
2026-12-03 14:34:57 UTC  CROP  X01 X01_c01.jpg scan_box=201,64,705,183 size=700x165 on=page.jpg
2026-12-03 14:35:46 UTC  READINGS  places=15 letters=29 seen_sha256=c11c6fce9f4d383770f90788a18dfd542b7a5268ab587fcbd08c299f938a6bdf
2026-12-03 14:41:44 UTC  APPLY  places=15 changed=6 page_sha256=fe2a0ef2d6ea2054d1408f711541dea96cf30913b0df638afa429ed8084b2471 answers_sha256=8f3f04a3d31041c00aef5d168d9cc490ba1d196787fa7d8d800298c2efdc48a8 unknown_commands=0
2026-12-03 14:41:44 UTC  DONE  all conditions hold
2026-12-03 14:42:54 UTC  DONE  all conditions hold
```
