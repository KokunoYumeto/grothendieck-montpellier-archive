# How the run worked: Q157x5a_07_157-5_562

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_07_157-5_562

Page: cote 157-5, scan 562. Written by tools/done.py from out/progress.log, 2026-12-03 17:13:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:07:36 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=17
2026-12-03 17:09:08 UTC  CROP  P01 P01_c01.jpg scan_box=396,185,538,282 size=700x478
2026-12-03 17:09:08 UTC  CROP  P03 P03_c01.jpg scan_box=1044,754,1155,856 size=700x643
2026-12-03 17:09:09 UTC  CROP  P04 P04_c01.jpg scan_box=1143,1102,1228,1209 size=556x700
2026-12-03 17:09:09 UTC  CROP  P05 P05_c01.jpg scan_box=1392,1405,1612,1510 size=700x334
2026-12-03 17:09:09 UTC  CROP  P06 P06_c01.jpg scan_box=1120,1548,1369,1653 size=700x295
2026-12-03 17:09:09 UTC  CROP  P07 P07_c01.jpg scan_box=1338,1630,1670,1758 size=700x270
2026-12-03 17:09:10 UTC  CROP  P08 P08_c01.jpg scan_box=241,1941,651,2041 size=700x171 on=G04
2026-12-03 17:09:10 UTC  CROP  P10 P10_c01.jpg scan_box=732,2039,1269,2149 size=700x143 on=G04
2026-12-03 17:09:10 UTC  CROP  P12 P12_c01.jpg scan_box=256,2217,352,2293 size=700x554
2026-12-03 17:09:10 UTC  CROP  P13 P13_c01.jpg scan_box=740,2135,882,2227 size=700x454
2026-12-03 17:09:11 UTC  CROP  P17 P17_c01.jpg scan_box=1568,2209,1663,2288 size=700x582
2026-12-03 17:10:33 UTC  CROP  X01 X01_c01.jpg scan_box=460,1028,763,1115 size=700x201 on=G02
2026-12-03 17:10:33 UTC  CROP  X01 X01_c02.jpg scan_box=882,990,1283,1079 size=700x155 on=G02
2026-12-03 17:10:57 UTC  READINGS  places=11 letters=11 seen_sha256=54c178e4e7e649c0c28963f5f1ea4bbfceb87184ab7fd786a51303feb5b762c8
2026-12-03 17:13:07 UTC  APPLY  places=11 changed=10 page_sha256=fb17a24ae1b5d82acb802036b78fbd5d43dc4086bfd90c8fbca5102d01172a34 answers_sha256=954165efb77a1287b3d85619d62dfa6dd921683deb912161cf5ebc2bf3a0f26b unknown_commands=0
2026-12-03 17:13:07 UTC  DONE  all conditions hold
```
