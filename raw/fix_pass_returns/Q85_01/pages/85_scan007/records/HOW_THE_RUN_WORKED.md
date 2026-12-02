# How the run worked: Q85_01_85_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_01_85_007

Page: cote 85, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P06 (none (G01 x1.00)).

## The log

```
2026-12-02 08:44:25 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=36
2026-12-02 08:45:55 UTC  CROP  P02 P02_c01.jpg scan_box=1232,64,1294,139 size=579x700
2026-12-02 08:45:55 UTC  CROP  P03 P03_c01.jpg scan_box=694,125,768,174 size=700x464
2026-12-02 08:45:55 UTC  CROP  P04 P04_c01.jpg scan_box=862,121,1049,179 size=700x217
2026-12-02 08:45:55 UTC  CROP  P05 P05_c01.jpg scan_box=894,186,1415,262 size=700x102
2026-12-02 08:45:55 UTC  CROP  P08 P08_c01.jpg scan_box=481,441,759,515 size=700x186
2026-12-02 08:45:56 UTC  CROP  P10 P10_c01.jpg scan_box=1188,622,1452,695 size=700x194
2026-12-02 08:45:56 UTC  CROP  P11 P11_c01.jpg scan_box=506,697,709,783 size=700x297
2026-12-02 08:45:56 UTC  CROP  P14 P14_c01.jpg scan_box=372,1056,641,1133 size=700x200
2026-12-02 08:45:56 UTC  CROP  P16 P16_c01.jpg scan_box=493,1127,867,1196 size=700x129
2026-12-02 08:45:56 UTC  CROP  P17 P17_c01.jpg scan_box=921,1123,1502,1200 size=700x93
2026-12-02 08:45:56 UTC  CROP  P18 P18_c01.jpg scan_box=263,1226,435,1284 size=700x236
2026-12-02 08:45:57 UTC  CROP  P19 P19_c01.jpg scan_box=502,1280,641,1343 size=700x317
2026-12-02 08:45:57 UTC  CROP  P20 P20_c01.jpg scan_box=663,1264,784,1364 size=700x579
2026-12-02 08:45:57 UTC  CROP  P22 P22_c01.jpg scan_box=1057,1352,1153,1419 size=700x489
2026-12-02 08:45:57 UTC  CROP  P23 P23_c01.jpg scan_box=397,1506,776,1573 size=700x124
2026-12-02 08:45:57 UTC  CROP  P23 P23_c02.jpg scan_box=777,1492,1253,1573 size=700x119
2026-12-02 08:45:57 UTC  CROP  P25 P25_c01.jpg scan_box=786,1609,1414,1688 size=700x88
2026-12-02 08:45:57 UTC  CROP  P26 P26_c01.jpg scan_box=1043,1566,1378,1634 size=700x142
2026-12-02 08:45:58 UTC  CROP  P28 P28_c01.jpg scan_box=441,1735,979,1831 size=700x125
2026-12-02 08:45:58 UTC  CROP  P28 P28_c02.jpg scan_box=930,1733,1321,1816 size=700x149
2026-12-02 08:45:58 UTC  CROP  P29 P29_c01.jpg scan_box=400,1858,856,1981 size=700x189
2026-12-02 08:45:58 UTC  CROP  P34 P34_c01.jpg scan_box=1501,1957,1672,2040 size=700x340
2026-12-02 08:45:58 UTC  CROP  P35 P35_c01.jpg scan_box=721,2008,1298,2130 size=700x148
2026-12-02 08:45:58 UTC  CROP  P35 P35_c02.jpg scan_box=1267,1995,1656,2124 size=700x232
2026-12-02 08:45:59 UTC  CROP  P36 P36_c01.jpg scan_box=331,2125,742,2226 size=700x172
2026-12-02 08:45:59 UTC  CROP  P36 P36_c02.jpg scan_box=790,2109,1364,2204 size=700x116
2026-12-02 08:45:59 UTC  CROP  P36 P36_c03.jpg scan_box=339,2257,1053,2346 size=700x87
2026-12-02 08:45:59 UTC  CROP  P37 P37_c01.jpg scan_box=7,1578,335,1965 size=593x700 on=page.jpg
2026-12-02 08:45:59 UTC  CROP  X01 X01_c01.jpg scan_box=234,804,698,870 size=700x100 on=G02
2026-12-02 08:45:59 UTC  CROP  X02 X02_c01.jpg scan_box=1219,1022,1333,1107 size=700x522 on=G02
2026-12-02 08:47:21 UTC  READINGS  places=23 letters=44 seen_sha256=5159f9f3277bafacf11394f06f073a18147ff219cdea317204e6d20a6fe1df4b
2026-12-02 08:51:16 UTC  APPLY  places=23 changed=17 page_sha256=0a3b1bfed5e272e8cd3319bb55b91e3ec172468381316daa7d20229102bfee75 answers_sha256=4788dda822e850bfb7c26ba7081b3245dc31cc49d4a0557cc31ed4926f49c37d unknown_commands=0
2026-12-02 08:51:16 UTC  DONE  all conditions hold
2026-12-02 08:54:27 UTC  APPLY  places=23 changed=17 page_sha256=0a3b1bfed5e272e8cd3319bb55b91e3ec172468381316daa7d20229102bfee75 answers_sha256=7ad71a1f00bad8357f5794e65fd8cee4c213498a294ba880e849439d3461cdfb unknown_commands=0
2026-12-02 08:54:27 UTC  DONE  all conditions hold
2026-12-02 08:55:47 UTC  DONE  all conditions hold
2026-12-02 09:01:23 UTC  DONE  all conditions hold
```
