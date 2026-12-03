# How the run worked: Q137_08_137_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_08_137_035

Page: cote 137, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 14:33:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:28:05 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=18
2026-12-03 14:29:21 UTC  CROP  P01 P01_c01.jpg scan_box=327,44,707,180 size=700x251 on=page.jpg
2026-12-03 14:29:21 UTC  CROP  P01 P01_c02.jpg scan_box=695,44,1171,180 size=700x200 on=page.jpg
2026-12-03 14:29:22 UTC  CROP  P02 P02_c01.jpg scan_box=399,198,551,260 size=700x286
2026-12-03 14:29:22 UTC  CROP  P03 P03_c01.jpg scan_box=427,273,884,386 size=700x173
2026-12-03 14:29:22 UTC  CROP  P03 P03_c02.jpg scan_box=644,268,1381,386 size=700x112 on=page.jpg
2026-12-03 14:29:22 UTC  CROP  P04 P04_c01.jpg scan_box=350,499,734,679 size=700x328 on=G01
2026-12-03 14:29:22 UTC  CROP  P04 P04_c02.jpg scan_box=703,497,1145,612 size=700x182 on=G01
2026-12-03 14:29:22 UTC  CROP  P04 P04_c03.jpg scan_box=1078,485,1370,589 size=700x249 on=page.jpg
2026-12-03 14:29:22 UTC  CROP  P05 P05_c01.jpg scan_box=721,727,794,777 size=700x479
2026-12-03 14:29:23 UTC  CROP  P06 P06_c01.jpg scan_box=939,801,1095,913 size=700x503
2026-12-03 14:29:23 UTC  CROP  P07 P07_c01.jpg scan_box=959,939,1135,1007 size=700x270
2026-12-03 14:29:23 UTC  CROP  P08 P08_c01.jpg scan_box=673,1053,835,1104 size=700x220
2026-12-03 14:29:23 UTC  CROP  P09 P09_c01.jpg scan_box=1066,1025,1143,1097 size=700x655
2026-12-03 14:29:23 UTC  CROP  P10 P10_c01.jpg scan_box=311,1130,499,1214 size=700x313
2026-12-03 14:29:23 UTC  CROP  P11 P11_c01.jpg scan_box=1110,1099,1189,1193 size=588x700
2026-12-03 14:29:24 UTC  CROP  P12 P12_c01.jpg scan_box=617,1211,736,1309 size=700x576
2026-12-03 14:29:24 UTC  CROP  P14 P14_c01.jpg scan_box=460,1439,583,1526 size=700x495
2026-12-03 14:29:24 UTC  CROP  P16 P16_c01.jpg scan_box=828,1715,949,1777 size=700x359
2026-12-03 14:29:24 UTC  CROP  P17 P17_c01.jpg scan_box=562,1800,883,1870 size=700x153
2026-12-03 14:29:24 UTC  CROP  P17 P17_c02.jpg scan_box=885,1797,1255,1903 size=700x201
2026-12-03 14:29:24 UTC  CROP  P18 P18_c01.jpg scan_box=521,1960,892,2069 size=700x206
2026-12-03 14:29:25 UTC  CROP  P18 P18_c02.jpg scan_box=893,1940,1370,2057 size=700x172
2026-12-03 14:29:25 UTC  CROP  P18 P18_c03.jpg scan_box=695,2052,1075,2181 size=700x238 on=page.jpg
2026-12-03 14:31:08 UTC  READINGS  places=16 letters=32 seen_sha256=f4dcaec6f073ae039da689d451f0af3af0a32709a83f88117e15e69ec5373282
2026-12-03 14:33:08 UTC  APPLY  places=16 changed=14 page_sha256=083a028150584a51cd980725f3e56be9af2ff8191d6b075acb8cbafa5462f0b6 answers_sha256=0c4f219f2db916d3a846bb441cc7947ce919912da9323a88f5714c7528d6fc6e unknown_commands=0
2026-12-03 14:33:08 UTC  DONE  all conditions hold
```
