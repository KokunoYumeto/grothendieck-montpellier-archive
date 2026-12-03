# How the run worked: Q57_39_57_291

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_39_57_291

Page: cote 57, scan 291. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:13:43 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=32
2026-12-03 15:15:00 UTC  CROP  P01 P01_c01.jpg scan_box=188,184,399,247 size=700x209
2026-12-03 15:15:00 UTC  CROP  P02 P02_c01.jpg scan_box=876,165,950,237 size=700x681
2026-12-03 15:15:00 UTC  CROP  P04 P04_c01.jpg scan_box=1362,261,1536,331 size=700x282
2026-12-03 15:15:01 UTC  CROP  P05 P05_c01.jpg scan_box=955,322,1217,386 size=700x171
2026-12-03 15:15:01 UTC  CROP  P06 P06_c01.jpg scan_box=199,392,446,452 size=700x170
2026-12-03 15:15:01 UTC  CROP  P08 P08_c01.jpg scan_box=510,524,588,599 size=700x673
2026-12-03 15:15:01 UTC  CROP  P10 P10_c01.jpg scan_box=1225,511,1623,606 size=700x167
2026-12-03 15:15:01 UTC  CROP  P11 P11_c01.jpg scan_box=228,649,670,722 size=700x116
2026-12-03 15:15:02 UTC  CROP  P12 P12_c01.jpg scan_box=838,640,906,698 size=700x597
2026-12-03 15:15:02 UTC  CROP  P13 P13_c01.jpg scan_box=233,719,324,811 size=692x700
2026-12-03 15:15:02 UTC  CROP  P14 P14_c01.jpg scan_box=821,700,902,767 size=700x579
2026-12-03 15:15:02 UTC  CROP  P15 P15_c01.jpg scan_box=402,785,484,843 size=700x495
2026-12-03 15:15:58 UTC  CROP  P16 P16_c01.jpg scan_box=526,782,813,855 size=700x178
2026-12-03 15:15:59 UTC  CROP  P17 P17_c01.jpg scan_box=1387,771,1475,847 size=700x605
2026-12-03 15:15:59 UTC  CROP  P19 P19_c01.jpg scan_box=252,1142,538,1241 size=700x242
2026-12-03 15:15:59 UTC  CROP  P21 P21_c01.jpg scan_box=606,1235,705,1319 size=700x594
2026-12-03 15:15:59 UTC  CROP  P26 P26_c01.jpg scan_box=836,1715,1125,1800 size=700x206
2026-12-03 15:15:59 UTC  CROP  P27 P27_c01.jpg scan_box=435,1814,536,1902 size=700x610
2026-12-03 15:16:00 UTC  CROP  P29 P29_c01.jpg scan_box=608,2036,1046,2124 size=700x141
2026-12-03 15:16:00 UTC  CROP  P33 P33_c01.jpg scan_box=19,689,297,960 size=700x682 on=page.jpg
2026-12-03 15:18:22 UTC  READINGS  places=20 letters=39 seen_sha256=4e233cfda6c1fd8466d9a6250b57572e606bacc97ed126a4fcfba6c657530ba6
2026-12-03 15:20:12 UTC  CROP  X06 X06_c01.jpg scan_box=505,1625,899,1710 size=700x151 on=G04
2026-12-03 15:20:12 UTC  CROP  X06 X06_c02.jpg scan_box=1330,1622,1458,1723 size=700x552 on=G04
2026-12-03 15:20:13 UTC  CROP  X01 X01_c01.jpg scan_box=1055,183,1350,256 size=700x173 on=G01
2026-12-03 15:20:14 UTC  CROP  X02 X02_c01.jpg scan_box=694,511,1155,600 size=700x135 on=G02
2026-12-03 15:20:14 UTC  CROP  X03 X03_c01.jpg scan_box=762,1133,844,1209 size=700x649 on=G03
2026-12-03 15:20:14 UTC  CROP  X04 X04_c01.jpg scan_box=461,1324,650,1395 size=700x263 on=G03
2026-12-03 15:20:14 UTC  CROP  X05 X05_c01.jpg scan_box=450,1490,533,1560 size=700x590 on=G04
2026-12-03 15:20:14 UTC  CROP  X07 X07_c01.jpg scan_box=337,1728,628,1812 size=700x202 on=G04
2026-12-03 15:20:15 UTC  CROP  X08 X08_c01.jpg scan_box=10,1657,363,1784 size=700x252 on=G04
2026-12-03 15:20:15 UTC  CROP  X09 X09_c01.jpg scan_box=1097,497,1340,625 size=700x369 on=G02
2026-12-03 15:24:16 UTC  APPLY  places=20 changed=25 page_sha256=829de0dd1c7f9a19c399db20e5630bf207ffd4b92f58b8c1bc75627ae7864bf0 answers_sha256=7a5bb3167d192abb41be1f9b2a02e23589cc8572ef2b9a563dce0331a5d65ff6 unknown_commands=0
2026-12-03 15:24:16 UTC  DONE  all conditions hold
2026-12-03 15:24:47 UTC  DONE  all conditions hold
```
