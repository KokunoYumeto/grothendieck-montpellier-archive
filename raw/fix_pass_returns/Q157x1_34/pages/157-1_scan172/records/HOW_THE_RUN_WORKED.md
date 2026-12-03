# How the run worked: Q157x1_34_157-1_172

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_34_157-1_172

Page: cote 157-1, scan 172. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 1 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:56 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=17
2026-12-03 15:24:43 UTC  CROP  P02 P02_c01.jpg scan_box=931,74,1453,199 size=700x168
2026-12-03 15:24:43 UTC  CROP  P03 P03_c01.jpg scan_box=835,480,1042,550 size=700x237
2026-12-03 15:24:43 UTC  CROP  P04 P04_c01.jpg scan_box=631,564,731,630 size=700x462
2026-12-03 15:24:43 UTC  CROP  P06 P06_c01.jpg scan_box=1035,1057,1352,1160 size=700x227
2026-12-03 15:24:44 UTC  CROP  P07 P07_c01.jpg scan_box=271,1232,512,1328 size=700x279
2026-12-03 15:24:44 UTC  CROP  P08 P08_c01.jpg scan_box=1175,1347,1661,1505 size=700x228
2026-12-03 15:24:44 UTC  CROP  P09 P09_c01.jpg scan_box=230,1547,664,1678 size=700x211
2026-12-03 15:24:44 UTC  CROP  P10 P10_c01.jpg scan_box=727,1515,1020,1627 size=700x268
2026-12-03 15:24:45 UTC  CROP  P13 P13_c01.jpg scan_box=311,1821,416,1880 size=700x393 on=G04
2026-12-03 15:24:45 UTC  CROP  P15 P15_c01.jpg scan_box=523,2051,1095,2161 size=700x135 on=G04
2026-12-03 15:24:45 UTC  CROP  P16 P16_c01.jpg scan_box=608,2247,678,2320 size=671x700
2026-12-03 15:24:45 UTC  CROP  P17 P17_c01.jpg scan_box=1284,2199,1368,2273 size=700x617
2026-12-03 15:25:30 UTC  CROP  P13 P13_c02.jpg scan_box=341,2035,454,2115 size=700x496 on=G04
2026-12-03 15:25:30 UTC  CROP  P13 P13_c03.jpg scan_box=733,1956,967,2048 size=700x275 on=G04
2026-12-03 15:25:49 UTC  READINGS  places=12 letters=12 seen_sha256=93a105b566764301f7e36d54652d0e42908e6bb73983953494b345d321dfa940
2026-12-03 15:27:31 UTC  CROP-REFUSED  P13 used=14 cap=14
2026-12-03 15:27:31 UTC  CROP  X01 X01_c01.jpg scan_box=338,173,410,252 size=638x700 on=G01
2026-12-03 15:27:32 UTC  CROP  X02 X02_c01.jpg scan_box=1159,1694,1493,1795 size=700x212 on=G03
2026-12-03 15:27:32 UTC  CROP  X03 X03_c01.jpg scan_box=1507,621,1622,684 size=700x383 on=G02
2026-12-03 15:27:32 UTC  CROP  X04 X04_c01.jpg scan_box=1437,612,1509,691 size=638x700 on=G02
2026-12-03 15:28:41 UTC  APPLY  places=12 changed=12 page_sha256=7a9f3930ad773963e7f73c4e3b1c9b68b4eec0b953a695eda8c868cb44531cb7 answers_sha256=dfef8332ca4fbfb92e0e520522d207fcc9069473a5d9b637aec2dfdc62365ef2 unknown_commands=0
2026-12-03 15:28:41 UTC  DONE  all conditions hold
```
