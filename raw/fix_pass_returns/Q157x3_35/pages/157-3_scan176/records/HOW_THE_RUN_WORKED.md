# How the run worked: Q157x3_35_157-3_176

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_35_157-3_176

Page: cote 157-3, scan 176. Written by tools/done.py from out/progress.log, 2026-12-03 18:35:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:26:50 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=25
2026-12-03 18:28:04 UTC  CROP  P01 P01_c01.jpg scan_box=1073,74,1165,134 size=700x457
2026-12-03 18:28:04 UTC  CROP  P01 P01_c02.jpg scan_box=1336,82,1446,139 size=700x363
2026-12-03 18:28:05 UTC  CROP  P02 P02_c01.jpg scan_box=697,120,805,184 size=700x415
2026-12-03 18:28:05 UTC  CROP  P04 P04_c01.jpg scan_box=1303,132,1368,194 size=700x668
2026-12-03 18:28:05 UTC  CROP  P05 P05_c01.jpg scan_box=245,170,495,253 size=700x232
2026-12-03 18:28:05 UTC  CROP  P07 P07_c01.jpg scan_box=757,361,1020,486 size=700x333
2026-12-03 18:28:05 UTC  CROP  P07 P07_c02.jpg scan_box=1332,357,1478,461 size=700x499
2026-12-03 18:28:05 UTC  CROP  P08 P08_c01.jpg scan_box=764,605,833,676 size=680x700
2026-12-03 18:28:06 UTC  CROP  P09 P09_c01.jpg scan_box=1237,547,1342,645 size=700x653
2026-12-03 18:28:06 UTC  CROP  P12 P12_c01.jpg scan_box=986,1160,1255,1268 size=700x281
2026-12-03 18:28:06 UTC  CROP  P13 P13_c01.jpg scan_box=1305,1167,1584,1260 size=700x233
2026-12-03 18:28:06 UTC  CROP  P18 P18_c01.jpg scan_box=404,1643,514,1776 size=579x700
2026-12-03 18:28:06 UTC  CROP  P19 P19_c01.jpg scan_box=641,1719,789,1825 size=700x501
2026-12-03 18:28:06 UTC  CROP  P20 P20_c01.jpg scan_box=1189,1694,1276,1786 size=662x700
2026-12-03 18:28:07 UTC  CROP  P22 P22_c01.jpg scan_box=532,2007,641,2105 size=700x629
2026-12-03 18:28:07 UTC  CROP  P24 P24_c01.jpg scan_box=1225,2090,1334,2165 size=700x482
2026-12-03 18:30:09 UTC  READINGS  places=14 letters=14 seen_sha256=39e956f379f5280613981fe7de792ad436b80978dd166e39fd75961b19943108
2026-12-03 18:32:07 UTC  CROP  X01 X01_c01.jpg scan_box=509,717,615,793 size=700x502 on=G02
2026-12-03 18:32:07 UTC  CROP  X02 X02_c01.jpg scan_box=798,905,918,986 size=700x472 on=G03
2026-12-03 18:35:14 UTC  APPLY  places=14 changed=7 page_sha256=36507f0d1ae4839d78393c7345aa1caeae0a9c4b320bfc945c151c96c56831b4 answers_sha256=1a61f91f82486fba6106d9a2dd77791fe4df1a5850b260560415987abe937f4c unknown_commands=0
2026-12-03 18:35:14 UTC  DONE  all conditions hold
2026-12-03 18:35:43 UTC  DONE  all conditions hold
```
