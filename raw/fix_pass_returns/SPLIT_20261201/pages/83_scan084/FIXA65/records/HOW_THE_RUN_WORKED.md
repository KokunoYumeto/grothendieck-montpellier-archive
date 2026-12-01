# How the run worked: FIXA65_83_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA65_83_084

Page: cote 83, scan 84. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:21:14 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=11
2026-12-01 15:21:27 UTC  CROP  P02 P02_c01.jpg scan_box=539,583,946,650 size=700x115
2026-12-01 15:21:27 UTC  CROP  P02 P02_c02.jpg scan_box=539,641,916,697 size=700x104
2026-12-01 15:21:27 UTC  CROP  P02 P02_c03.jpg scan_box=1045,581,1661,677 size=700x109
2026-12-01 15:21:27 UTC  CROP  P02 P02_c04.jpg scan_box=1407,515,1663,633 size=700x323
2026-12-01 15:21:27 UTC  CROP  P03 P03_c01.jpg scan_box=1025,828,1385,889 size=700x119
2026-12-01 15:21:27 UTC  CROP  P05 P05_c01.jpg scan_box=225,1008,461,1081 size=700x217
2026-12-01 15:21:27 UTC  CROP  P06 P06_c01.jpg scan_box=564,1211,826,1288 size=700x206
2026-12-01 15:21:27 UTC  CROP  P08 P08_c01.jpg scan_box=235,1533,359,1603 size=700x395
2026-12-01 15:21:27 UTC  CROP  P09 P09_c01.jpg scan_box=884,1523,1027,1587 size=700x313
2026-12-01 15:21:27 UTC  CROP  P10 P10_c01.jpg scan_box=705,1611,856,1702 size=700x422
2026-12-01 15:21:27 UTC  CROP  P10 P10_c02.jpg scan_box=982,1597,1152,1696 size=700x408
2026-12-01 15:21:27 UTC  CROP  P12 P12_c01.jpg scan_box=524,1938,1048,2028 size=700x120
2026-12-01 15:21:27 UTC  CROP  P13 P13_c01.jpg scan_box=403,2051,765,2115 size=700x124
2026-12-01 15:21:27 UTC  CROP  P14 P14_c01.jpg scan_box=563,2276,722,2335 size=700x260
2026-12-01 15:21:27 UTC  CROP  P15 P15_c01.jpg scan_box=1114,2278,1213,2336 size=700x410
2026-12-01 15:21:47 UTC  READINGS  places=11 letters=18 seen_sha256=4d812a35115d55809e29fa03fe1a1d4c746869153a6fd6d55b63aebdc858afde
2026-12-01 15:24:21 UTC  CROP  P10 P10_c03.jpg scan_box=209,1624,305,1722 size=686x700 on=G03
2026-12-01 15:24:21 UTC  CROP  P14 P14_c02.jpg scan_box=450,2271,740,2341 size=700x169 on=G05
2026-12-01 15:24:21 UTC  CROP  P02 P02_c05.jpg scan_box=856,581,972,650 size=700x416 on=G01
2026-12-01 15:24:21 UTC  CROP  P02 P02_c06.jpg scan_box=844,641,932,706 size=700x517 on=G01
2026-12-01 15:24:22 UTC  CROP  P05 P05_c02.jpg scan_box=222,1013,493,1076 size=700x163 on=G01
2026-12-01 15:24:22 UTC  CROP  P09 P09_c02.jpg scan_box=878,1526,1030,1596 size=700x322 on=G03
2026-12-01 15:25:54 UTC  APPLY  places=11 changed=5 page_sha256=5e998b3da09d0ec5c12ae0549a200a866313eb43685f3d6de1b31b8b1cd482c5 answers_sha256=2640af5d35a261e6d470d2281d6adbddae4b84e6c1a2a7d48693e3610f30a9fb unknown_commands=0
2026-12-01 15:25:55 UTC  DONE  all conditions hold
2026-12-01 15:38:53 UTC  DONE  all conditions hold
```
