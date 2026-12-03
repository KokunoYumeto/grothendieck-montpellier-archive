# How the run worked: Q156x6_10_156-6_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_10_156-6_080

Page: cote 156-6, scan 80. Written by tools/done.py from out/progress.log, 2026-12-03 12:28:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:23:26 UTC  PLACES  places=18 pictures=4 his=2 placed_by_map=21
2026-12-03 12:24:15 UTC  CROP  P01 P01_c01.jpg scan_box=667,31,744,105 size=700x673
2026-12-03 12:24:15 UTC  CROP  P02 P02_c01.jpg scan_box=1322,145,1679,357 size=700x416
2026-12-03 12:24:15 UTC  CROP  P02 P02_c02.jpg scan_box=843,337,1617,446 size=700x99
2026-12-03 12:24:15 UTC  CROP  P03 P03_c01.jpg scan_box=1234,450,1332,553 size=666x700
2026-12-03 12:24:15 UTC  CROP  P04 P04_c01.jpg scan_box=1459,439,1604,544 size=700x507
2026-12-03 12:24:16 UTC  CROP  P05 P05_c01.jpg scan_box=277,566,599,638 size=700x157
2026-12-03 12:24:16 UTC  CROP  P06 P06_c01.jpg scan_box=792,535,1033,606 size=700x206
2026-12-03 12:24:16 UTC  CROP  P07 P07_c01.jpg scan_box=480,639,804,704 size=700x140
2026-12-03 12:24:16 UTC  CROP  P08 P08_c01.jpg scan_box=951,698,1206,771 size=700x200
2026-12-03 12:24:16 UTC  CROP  P09 P09_c01.jpg scan_box=446,813,620,924 size=700x447
2026-12-03 12:24:16 UTC  CROP  P12 P12_c01.jpg scan_box=1369,877,1675,981 size=700x238
2026-12-03 12:24:16 UTC  CROP  P13 P13_c01.jpg scan_box=785,971,1034,1074 size=700x290
2026-12-03 12:24:17 UTC  CROP  P14 P14_c01.jpg scan_box=512,1121,998,1477 size=700x513
2026-12-03 12:24:17 UTC  CROP  P14 P14_c02.jpg scan_box=771,1253,1171,1614 size=700x632
2026-12-03 12:24:17 UTC  CROP  P15 P15_c01.jpg scan_box=978,1742,1566,1988 size=700x293
2026-12-03 12:24:17 UTC  CROP  P17 P17_c01.jpg scan_box=638,2084,724,2143 size=700x480
2026-12-03 12:24:17 UTC  CROP  P19 P19_c01.jpg scan_box=490,2213,779,2288 size=700x182
2026-12-03 12:24:17 UTC  CROP  P20 P20_c01.jpg scan_box=1469,2201,1629,2284 size=700x363
2026-12-03 12:25:21 UTC  CROP  P02 P02_c03.jpg scan_box=906,351,1030,424 size=700x412
2026-12-03 12:25:21 UTC  CROP  P15 P15_c02.jpg scan_box=1190,1692,1674,1848 size=700x226 on=page.jpg
2026-12-03 12:26:02 UTC  READINGS  places=18 letters=36 seen_sha256=8488541e4d2f5639dfa50546c53837b5bd1a3bb5a3bb2dbfdd50f2347c6d740b
2026-12-03 12:27:20 UTC  CROP  P02 P02_c04.jpg scan_box=133,289,221,368 size=700x628
2026-12-03 12:28:26 UTC  APPLY  places=18 changed=11 page_sha256=532aa6b380cfa97fd6ac6260044b1b77a91f1d5240a1ec8fbae1adc18c7ecd7c answers_sha256=58efe58c7436b340752e13c4e62005b031b98b6e2ba251cae112a67ce253e80b unknown_commands=0
2026-12-03 12:28:26 UTC  DONE  all conditions hold
```
