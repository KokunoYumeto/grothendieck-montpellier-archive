# How the run worked: Q138_11_138_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_11_138_066

Page: cote 138, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 08:37:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:27:01 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=24
2026-12-03 08:28:11 UTC  CROP  P01 P01_c01.jpg scan_box=277,56,723,175 size=700x187
2026-12-03 08:28:11 UTC  CROP  P01 P01_c02.jpg scan_box=728,18,1196,90 size=700x108
2026-12-03 08:28:12 UTC  CROP  P06 P06_c01.jpg scan_box=214,760,305,827 size=700x515
2026-12-03 08:28:12 UTC  CROP  P08 P08_c01.jpg scan_box=639,767,788,821 size=700x254
2026-12-03 08:28:12 UTC  CROP  P09 P09_c01.jpg scan_box=799,761,1002,819 size=700x200
2026-12-03 08:28:13 UTC  CROP  P10 P10_c01.jpg scan_box=744,866,847,931 size=700x442
2026-12-03 08:28:13 UTC  CROP  P13 P13_c01.jpg scan_box=629,1334,819,1430 size=700x354
2026-12-03 08:28:14 UTC  CROP  P13 P13_c02.jpg scan_box=862,1330,1092,1431 size=700x307
2026-12-03 08:28:14 UTC  CROP  P14 P14_c01.jpg scan_box=370,1519,462,1590 size=700x540
2026-12-03 08:28:14 UTC  CROP  P15 P15_c01.jpg scan_box=978,1517,1116,1572 size=700x279
2026-12-03 08:28:15 UTC  CROP  P16 P16_c01.jpg scan_box=1490,1520,1645,1610 size=700x406
2026-12-03 08:28:15 UTC  CROP  P17 P17_c01.jpg scan_box=977,1609,1206,1666 size=700x174
2026-12-03 08:28:16 UTC  CROP  P18 P18_c01.jpg scan_box=985,1657,1583,1764 size=700x125
2026-12-03 08:28:16 UTC  CROP  P19 P19_c01.jpg scan_box=936,1867,1115,1914 size=700x184
2026-12-03 08:28:17 UTC  CROP  P20 P20_c01.jpg scan_box=824,1913,914,1960 size=700x366
2026-12-03 08:28:17 UTC  CROP  P22 P22_c01.jpg scan_box=581,2155,650,2217 size=700x629
2026-12-03 08:28:18 UTC  CROP  P23 P23_c01.jpg scan_box=1100,2157,1392,2224 size=700x161
2026-12-03 08:28:18 UTC  CROP  P24 P24_c01.jpg scan_box=699,2250,1392,2327 size=700x78
2026-12-03 08:29:52 UTC  CROP  P01 P01_c03.jpg scan_box=201,174,509,231 size=700x130
2026-12-03 08:29:53 UTC  CROP  P13 P13_c03.jpg scan_box=370,1436,731,1518 size=700x159
2026-12-03 08:31:12 UTC  READINGS  places=21 letters=39 seen_sha256=cbdd867a825fb8ddcbbc2662f113d6268019c0a38f007de9c92e238bf5e5f2b9
2026-12-03 08:33:42 UTC  CROP  P24 P24_c02.jpg scan_box=1312,2247,1572,2343 size=700x258 on=page.jpg
2026-12-03 08:33:42 UTC  CROP  P25 P25_c01.jpg scan_box=961,8,1077,80 size=700x434 on=G01
2026-12-03 08:33:43 UTC  CROP  P26 P26_c01.jpg scan_box=196,166,507,237 size=700x160 on=G01
2026-12-03 08:33:43 UTC  CROP  P27 P27_c01.jpg scan_box=1312,950,1629,1112 size=700x358 on=G03
2026-12-03 08:33:43 UTC  CROP  P28 P28_c01.jpg scan_box=1412,1518,1676,1590 size=700x191 on=page.jpg
2026-12-03 08:33:44 UTC  CROP  X01 X01_c01.jpg scan_box=502,1442,729,1517 size=700x231 on=G03
2026-12-03 08:34:22 UTC  CROP  P28 P28_c02.jpg scan_box=1520,1567,1586,1624 size=700x605 on=G04
2026-12-03 08:37:04 UTC  APPLY  places=21 changed=13 page_sha256=f1f2757211feb6229f990012150e5323a04cfed6fe9ffd93be690de5c74bb755 answers_sha256=0bda4a63d4710579e6c5dd792a60caffd32dcf8963358610495dc26a18d6a50e unknown_commands=0
2026-12-03 08:37:04 UTC  DONE  all conditions hold
```
