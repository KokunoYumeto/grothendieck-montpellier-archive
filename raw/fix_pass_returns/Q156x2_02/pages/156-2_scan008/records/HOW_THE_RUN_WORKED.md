# How the run worked: Q156x2_02_156-2_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_02_156-2_008

Page: cote 156-2, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 14:34:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:29:05 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=23
2026-12-03 14:30:02 UTC  CROP  P01 P01_c01.jpg scan_box=250,86,699,216 size=700x203
2026-12-03 14:30:02 UTC  CROP  P02 P02_c01.jpg scan_box=1302,15,1661,171 size=700x304
2026-12-03 14:30:03 UTC  CROP  P07 P07_c01.jpg scan_box=955,470,1131,538 size=700x270
2026-12-03 14:30:03 UTC  CROP  P08 P08_c01.jpg scan_box=246,544,1004,729 size=700x171
2026-12-03 14:30:04 UTC  CROP  P10 P10_c01.jpg scan_box=1516,742,1661,817 size=700x362
2026-12-03 14:30:04 UTC  CROP  P13 P13_c01.jpg scan_box=1318,960,1513,1036 size=700x273
2026-12-03 14:30:04 UTC  CROP  P14 P14_c01.jpg scan_box=1320,1027,1658,1133 size=700x220
2026-12-03 14:30:05 UTC  CROP  P17 P17_c01.jpg scan_box=256,1570,472,1648 size=700x253
2026-12-03 14:30:05 UTC  CROP  P18 P18_c01.jpg scan_box=281,1646,594,1729 size=700x186
2026-12-03 14:30:06 UTC  CROP  P19 P19_c01.jpg scan_box=1237,1573,1393,1661 size=700x395
2026-12-03 14:30:06 UTC  CROP  P20 P20_c01.jpg scan_box=474,1746,524,1816 size=500x700
2026-12-03 14:30:07 UTC  CROP  P22 P22_c01.jpg scan_box=330,1849,787,2035 size=700x285
2026-12-03 14:30:07 UTC  CROP  P22 P22_c02.jpg scan_box=1234,1814,1579,1974 size=700x325
2026-12-03 14:30:08 UTC  CROP  P25 P25_c01.jpg scan_box=21,1087,203,1231 size=700x554 on=G03
2026-12-03 14:31:22 UTC  READINGS  places=15 letters=30 seen_sha256=361056032f5cbb4859d355ce12649d043ce65f13b06b7ed40596c2c7adb6314f
2026-12-03 14:32:15 UTC  CROP  X01 X01_c01.jpg scan_box=1402,861,1512,924 size=700x401 on=G03
2026-12-03 14:32:15 UTC  CROP  X02 X02_c01.jpg scan_box=1394,1148,1496,1201 size=700x364 on=G03
2026-12-03 14:32:16 UTC  CROP  X03 X03_c01.jpg scan_box=576,2189,631,2227 size=700x484 on=G05
2026-12-03 14:33:59 UTC  APPLY  places=15 changed=7 page_sha256=9022a8dc5c5bfab2f3e2c494f2b8dd809fe5cf87448252c96bb6e02b2746e043 answers_sha256=083ba2f260ed0b7ff6f935dafc3afc28ca71380a48845282ae48f450740e621d unknown_commands=0
2026-12-03 14:34:00 UTC  DONE  all conditions hold
```
