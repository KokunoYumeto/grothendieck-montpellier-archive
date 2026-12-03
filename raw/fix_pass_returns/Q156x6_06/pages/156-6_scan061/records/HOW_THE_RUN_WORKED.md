# How the run worked: Q156x6_06_156-6_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_06_156-6_061

Page: cote 156-6, scan 61. Written by tools/done.py from out/progress.log, 2026-12-03 12:09:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:02:44 UTC  PLACES  places=25 pictures=4 his=1 placed_by_map=29
2026-12-03 12:04:37 UTC  CROP  P03 P03_c01.jpg scan_box=609,458,865,571 size=700x309
2026-12-03 12:04:37 UTC  CROP  P04 P04_c01.jpg scan_box=1163,450,1438,535 size=700x216
2026-12-03 12:04:38 UTC  CROP  P06 P06_c01.jpg scan_box=1243,596,1582,722 size=700x260
2026-12-03 12:04:38 UTC  CROP  P08 P08_c01.jpg scan_box=643,722,893,842 size=700x336
2026-12-03 12:04:38 UTC  CROP  P09 P09_c01.jpg scan_box=1180,691,1271,787 size=664x700
2026-12-03 12:04:38 UTC  CROP  P10 P10_c01.jpg scan_box=591,845,703,952 size=700x669
2026-12-03 12:04:38 UTC  CROP  P12 P12_c01.jpg scan_box=289,954,422,1029 size=700x395
2026-12-03 12:04:38 UTC  CROP  P13 P13_c01.jpg scan_box=473,924,703,1037 size=700x344
2026-12-03 12:04:38 UTC  CROP  P13 P13_c02.jpg scan_box=996,883,1250,1003 size=700x331
2026-12-03 12:04:39 UTC  CROP  P14 P14_c01.jpg scan_box=1470,871,1646,974 size=700x410
2026-12-03 12:04:39 UTC  CROP  P15 P15_c01.jpg scan_box=286,1085,462,1173 size=700x350
2026-12-03 12:04:39 UTC  CROP  P16 P16_c01.jpg scan_box=538,1038,779,1144 size=700x308
2026-12-03 12:04:39 UTC  CROP  P17 P17_c01.jpg scan_box=1064,1017,1287,1110 size=700x292
2026-12-03 12:04:39 UTC  CROP  P18 P18_c01.jpg scan_box=297,1163,821,1322 size=700x212
2026-12-03 12:04:39 UTC  CROP  P19 P19_c01.jpg scan_box=936,1302,1030,1433 size=502x700
2026-12-03 12:04:39 UTC  CROP  P20 P20_c01.jpg scan_box=530,1391,898,1505 size=700x217
2026-12-03 12:04:40 UTC  CROP  P21 P21_c01.jpg scan_box=980,1337,1476,1481 size=700x203 on=G03
2026-12-03 12:04:40 UTC  CROP  P22 P22_c01.jpg scan_box=536,1517,1014,1604 size=700x127
2026-12-03 12:04:40 UTC  CROP  P24 P24_c01.jpg scan_box=1455,1572,1664,1652 size=700x268
2026-12-03 12:04:40 UTC  CROP  P25 P25_c01.jpg scan_box=826,1721,897,1809 size=565x700
2026-12-03 12:04:40 UTC  CROP  P26 P26_c01.jpg scan_box=1153,1667,1375,1785 size=700x372
2026-12-03 12:04:40 UTC  CROP  P27 P27_c01.jpg scan_box=619,1834,714,1959 size=532x700
2026-12-03 12:04:40 UTC  CROP  P28 P28_c01.jpg scan_box=1073,1776,1246,1922 size=700x591
2026-12-03 12:04:41 UTC  CROP  P29 P29_c01.jpg scan_box=282,2066,527,2243 size=700x506
2026-12-03 12:04:41 UTC  CROP  P29 P29_c02.jpg scan_box=891,2062,1059,2159 size=700x404
2026-12-03 12:04:41 UTC  CROP  P29 P29_c03.jpg scan_box=567,2235,850,2315 size=700x198
2026-12-03 12:04:41 UTC  CROP  P29 P29_c04.jpg scan_box=1411,2222,1616,2317 size=700x324
2026-12-03 12:06:07 UTC  CROP  P10 P10_c02.jpg scan_box=554,812,714,1037 size=498x700
2026-12-03 12:06:07 UTC  CROP  P29 P29_c05.jpg scan_box=143,2099,340,2311 size=650x700 on=page.jpg
2026-12-03 12:06:55 UTC  READINGS  places=25 letters=47 seen_sha256=66783181323bb6ab670b41778737206ba735de8a587beec46d729b24d9b727b7
2026-12-03 12:08:11 UTC  CROP  P22 P22_c02.jpg scan_box=1035,1491,1194,1582 size=700x401
2026-12-03 12:09:59 UTC  APPLY  places=25 changed=11 page_sha256=55dd8fd2c5c3477f259c19805849b535c25326b33be6c607c6b4dc36ad77b31e answers_sha256=c426dcbc0af4dbb42facf0e40715e2840c7575734bebb2aa0d539d806dca7d2c unknown_commands=0
2026-12-03 12:09:59 UTC  DONE  all conditions hold
```
