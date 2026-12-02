# How the run worked: Q19_09_19_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_09_19_047

Page: cote 19, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:00 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=32
2026-12-02 11:35:32 UTC  CROP  P01 P01_c01.jpg scan_box=968,354,1076,424 size=700x454
2026-12-02 11:35:32 UTC  CROP  P02 P02_c01.jpg scan_box=1327,362,1448,430 size=700x393
2026-12-02 11:35:32 UTC  CROP  P03 P03_c01.jpg scan_box=255,472,431,544 size=700x286
2026-12-02 11:35:33 UTC  CROP  P04 P04_c01.jpg scan_box=496,475,661,537 size=700x263
2026-12-02 11:35:33 UTC  CROP  P06 P06_c01.jpg scan_box=455,562,517,617 size=700x621
2026-12-02 11:35:33 UTC  CROP  P07 P07_c01.jpg scan_box=463,620,537,681 size=700x577
2026-12-02 11:35:33 UTC  CROP  P08 P08_c01.jpg scan_box=807,611,941,677 size=700x345
2026-12-02 11:35:33 UTC  CROP  P09 P09_c01.jpg scan_box=563,716,726,790 size=700x318
2026-12-02 11:35:33 UTC  CROP  P09 P09_c02.jpg scan_box=563,808,710,873 size=700x310
2026-12-02 11:35:34 UTC  CROP  P11 P11_c01.jpg scan_box=687,1022,990,1164 size=700x328
2026-12-02 11:35:34 UTC  CROP  P13 P13_c01.jpg scan_box=648,1342,928,1443 size=700x252
2026-12-02 11:36:05 UTC  CROP  P14 P14_c01.jpg scan_box=604,1541,665,1601 size=700x689
2026-12-02 11:36:05 UTC  CROP  P15 P15_c01.jpg scan_box=701,1542,908,1598 size=700x189
2026-12-02 11:36:06 UTC  CROP  P17 P17_c01.jpg scan_box=608,1605,674,1663 size=700x615
2026-12-02 11:36:06 UTC  CROP  P18 P18_c01.jpg scan_box=702,1606,804,1665 size=700x405
2026-12-02 11:36:06 UTC  CROP  P19 P19_c01.jpg scan_box=963,1589,1025,1646 size=700x644
2026-12-02 11:36:06 UTC  CROP  P20 P20_c01.jpg scan_box=701,1687,857,1749 size=700x278
2026-12-02 11:36:06 UTC  CROP  P22 P22_c01.jpg scan_box=1065,1659,1405,1766 size=700x220
2026-12-02 11:36:06 UTC  CROP  P22 P22_c02.jpg scan_box=1389,1661,1665,1764 size=700x261
2026-12-02 11:36:07 UTC  CROP  P24 P24_c01.jpg scan_box=601,1799,820,1876 size=700x246
2026-12-02 11:36:07 UTC  CROP  P26 P26_c01.jpg scan_box=675,1872,1109,1934 size=700x100
2026-12-02 11:36:07 UTC  CROP  P27 P27_c01.jpg scan_box=315,1927,801,1977 size=700x72
2026-12-02 11:36:07 UTC  CROP  P28 P28_c01.jpg scan_box=806,1963,1030,2035 size=700x225
2026-12-02 11:36:07 UTC  CROP  P29 P29_c01.jpg scan_box=1035,1951,1290,2030 size=700x217
2026-12-02 11:36:07 UTC  CROP  P31 P31_c01.jpg scan_box=704,2055,855,2111 size=700x260
2026-12-02 11:36:08 UTC  CROP  P33 P33_c01.jpg scan_box=91,868,496,1113 size=700x423 on=page.jpg
2026-12-02 11:36:08 UTC  CROP  P34 P34_c01.jpg scan_box=45,1127,320,1448 size=600x700 on=page.jpg
2026-12-02 11:37:31 UTC  READINGS  places=25 letters=50 seen_sha256=d7488a70c4f8435ea8603e04ad1a01dff57ac876ecb24f5921b1a0dff8557f26
2026-12-02 11:39:16 UTC  CROP  X01 X01_c01.jpg scan_box=978,2030,1184,2119 size=700x302 on=G05
2026-12-02 11:40:55 UTC  APPLY  places=25 changed=8 page_sha256=7d0ebed7c82ab39d3bd6a6c83e3082987a8f26547fab27593bdee714401a3dba answers_sha256=2986b71ba1f80577fbc25c56f24f33a996212a336d59fc8a2c0b6c9f94c1b090 unknown_commands=0
2026-12-02 11:40:55 UTC  DONE  all conditions hold
2026-12-02 12:10:27 UTC  DONE  all conditions hold
```
