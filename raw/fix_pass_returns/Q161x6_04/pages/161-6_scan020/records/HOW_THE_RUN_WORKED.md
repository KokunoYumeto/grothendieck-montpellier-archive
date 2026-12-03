# How the run worked: Q161x6_04_161-6_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_04_161-6_020

Page: cote 161-6, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 08:27:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 6 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:16:51 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=7
2026-12-03 08:19:27 UTC  CROP  P01 P01_c01.jpg scan_box=1509,50,1655,204 size=664x700 on=page.jpg
2026-12-03 08:19:27 UTC  CROP  P02 P02_c01.jpg scan_box=1567,36,1632,109 size=623x700 on=page.jpg
2026-12-03 08:19:27 UTC  CROP  P03 P03_c01.jpg scan_box=1453,327,1585,633 size=302x700 on=page.jpg
2026-12-03 08:19:27 UTC  CROP  P04 P04_c01.jpg scan_box=1520,800,1655,921 size=700x627 on=page.jpg
2026-12-03 08:19:27 UTC  CROP  P05 P05_c01.jpg scan_box=1587,517,1655,700 size=260x700 on=page.jpg
2026-12-03 08:19:27 UTC  CROP  P06 P06_c01.jpg scan_box=1442,710,1646,893 size=700x628 on=page.jpg
2026-12-03 08:19:28 UTC  CROP  P07 P07_c01.jpg scan_box=1352,722,1478,1080 size=246x700 on=page.jpg
2026-12-03 08:19:28 UTC  CROP  P08 P08_c01.jpg scan_box=1101,786,1272,1066 size=428x700 on=page.jpg
2026-12-03 08:19:28 UTC  CROP  P09 P09_c01.jpg scan_box=908,596,1048,1066 size=209x700 on=page.jpg
2026-12-03 08:19:28 UTC  CROP  P10 P10_c01.jpg scan_box=824,640,894,1075 size=113x700 on=page.jpg
2026-12-03 08:19:28 UTC  CROP  P11 P11_c01.jpg scan_box=737,204,866,375 size=528x700 on=page.jpg
2026-12-03 08:19:28 UTC  CROP  P12 P12_c01.jpg scan_box=765,355,906,507 size=649x700 on=page.jpg
2026-12-03 08:19:28 UTC  CROP  P13 P13_c01.jpg scan_box=687,439,769,546 size=536x700 on=page.jpg
2026-12-03 08:19:29 UTC  CROP  P14 P14_c01.jpg scan_box=721,797,841,1075 size=302x700 on=page.jpg
2026-12-03 08:19:29 UTC  CROP  P15 P15_c01.jpg scan_box=522,347,604,619 size=211x700 on=page.jpg
2026-12-03 08:19:29 UTC  CROP  P16 P16_c01.jpg scan_box=433,327,537,588 size=279x700 on=page.jpg
2026-12-03 08:19:29 UTC  CROP  P17 P17_c01.jpg scan_box=125,305,321,1061 size=181x700 on=page.jpg
2026-12-03 08:20:40 UTC  CROP  P15 P15_c02.jpg scan_box=508,517,620,753 size=332x700 on=page.jpg
2026-12-03 08:20:40 UTC  CROP  P16 P16_c02.jpg scan_box=424,495,531,703 size=360x700 on=page.jpg
2026-12-03 08:20:40 UTC  CROP  P17 P17_c02.jpg scan_box=33,433,145,1041 size=129x700 on=page.jpg
2026-12-03 08:21:58 UTC  READINGS  places=19 letters=36 seen_sha256=9888ebf2bf70391d31e22311004f216ca131e56b8ae4896a4ccdff320525f379
2026-12-03 08:23:22 UTC  CROP  P05 P05_c02.jpg scan_box=1467,733,1551,834 size=582x700 on=page.jpg
2026-12-03 08:23:22 UTC  CROP  P08 P08_c02.jpg scan_box=1288,394,1470,714 size=398x700 on=page.jpg
2026-12-03 08:23:22 UTC  CROP  P16 P16_c03.jpg scan_box=301,517,416,689 size=468x700 on=page.jpg
2026-12-03 08:23:59 UTC  CROP  P18 P18_c01.jpg scan_box=199,182,659,295 size=700x172 on=G01
2026-12-03 08:24:00 UTC  CROP  P19 P19_c01.jpg scan_box=845,367,1188,482 size=700x235 on=G02
2026-12-03 08:27:33 UTC  APPLY  places=19 changed=8 page_sha256=235e8d2f97ddd4fd026037616c1686c28a76aaa843eef1042c894d6f6b4bfc9f answers_sha256=19bd360f77b381b2fc026d5e2035f150c7df0f73b1ff710c83dc0b5afc91b141 unknown_commands=0
2026-12-03 08:27:33 UTC  DONE  all conditions hold
```
