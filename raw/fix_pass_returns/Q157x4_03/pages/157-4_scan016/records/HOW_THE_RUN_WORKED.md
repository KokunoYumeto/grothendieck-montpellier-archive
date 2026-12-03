# How the run worked: Q157x4_03_157-4_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_03_157-4_016

Page: cote 157-4, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:03 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=26
2026-12-03 15:54:03 UTC  CROP  P01 P01_c01.jpg scan_box=427,213,520,300 size=700x655
2026-12-03 15:54:03 UTC  CROP  P05 P05_c01.jpg scan_box=804,450,1004,663 size=657x700
2026-12-03 15:54:04 UTC  CROP  P05 P05_c02.jpg scan_box=460,587,619,683 size=700x423
2026-12-03 15:54:05 UTC  CROP  P06 P06_c01.jpg scan_box=1222,504,1428,599 size=700x323
2026-12-03 15:54:05 UTC  CROP  P08 P08_c01.jpg scan_box=1063,720,1150,821 size=603x700
2026-12-03 15:54:06 UTC  CROP  P08 P08_c02.jpg scan_box=1186,719,1462,804 size=700x216
2026-12-03 15:54:06 UTC  CROP  P09 P09_c01.jpg scan_box=616,971,769,1052 size=700x371
2026-12-03 15:54:07 UTC  CROP  P12 P12_c01.jpg scan_box=220,1515,562,1661 size=700x299
2026-12-03 15:54:07 UTC  CROP  P14 P14_c01.jpg scan_box=1145,1452,1462,1572 size=700x265
2026-12-03 15:54:08 UTC  CROP  P15 P15_c01.jpg scan_box=772,1602,878,1677 size=700x495
2026-12-03 15:54:08 UTC  CROP  P17 P17_c01.jpg scan_box=1229,1616,1389,1720 size=700x455
2026-12-03 15:54:09 UTC  CROP  P18 P18_c01.jpg scan_box=1092,1717,1199,1823 size=700x693
2026-12-03 15:54:09 UTC  CROP  P24 P24_c01.jpg scan_box=695,2086,850,2171 size=700x384
2026-12-03 15:54:10 UTC  CROP  P25 P25_c01.jpg scan_box=1325,2139,1462,2232 size=700x475
2026-12-03 15:54:11 UTC  CROP  P27 P27_c01.jpg scan_box=7,491,331,886 size=574x700 on=page
2026-12-03 15:56:24 UTC  CROP  X01 X01_c01.jpg scan_box=1498,650,1634,709 size=700x304 on=G02
2026-12-03 15:56:24 UTC  CROP  X02 X02_c01.jpg scan_box=1121,1810,1337,1896 size=700x279 on=G04
2026-12-03 15:56:49 UTC  READINGS  places=13 letters=13 seen_sha256=c1d867cbfa49446d3c2156a240d8583bc5d03e27044343920481b76a08cc55cc
2026-12-03 16:00:00 UTC  CROP  X03 X03_c01.jpg scan_box=952,1572,1168,1677 size=700x340 on=G04
2026-12-03 16:01:38 UTC  CROP  X04 X04_c01.jpg scan_box=1420,1690,1582,1779 size=700x385 on=G04
2026-12-03 16:03:14 UTC  APPLY  places=13 changed=14 page_sha256=f37436cab49528aae96cc05990a1c544f381f64c0501bfd645735aeaa4bafafa answers_sha256=02630f3eb63eb6cc5085ae8869d56464bf396a52eea202bdfb7caeb37ea1bf61 unknown_commands=0
2026-12-03 16:03:14 UTC  DONE  all conditions hold
2026-12-03 16:05:48 UTC  DONE  all conditions hold
```
