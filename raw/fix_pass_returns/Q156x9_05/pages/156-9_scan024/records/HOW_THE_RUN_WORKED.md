# How the run worked: Q156x9_05_156-9_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_05_156-9_024

Page: cote 156-9, scan 24. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:37 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=26
2026-12-03 15:20:52 UTC  CROP  P01 P01_c01.jpg scan_box=297,66,570,149 size=700x213
2026-12-03 15:20:53 UTC  CROP  P02 P02_c01.jpg scan_box=1024,49,1517,132 size=700x118
2026-12-03 15:20:53 UTC  CROP  P03 P03_c01.jpg scan_box=819,219,1249,301 size=700x133
2026-12-03 15:20:53 UTC  CROP  P05 P05_c01.jpg scan_box=487,616,896,707 size=700x156
2026-12-03 15:20:53 UTC  CROP  P05 P05_c02.jpg scan_box=938,625,1586,724 size=700x107
2026-12-03 15:20:54 UTC  CROP  P06 P06_c01.jpg scan_box=1024,776,1186,837 size=700x264
2026-12-03 15:20:54 UTC  CROP  P07 P07_c01.jpg scan_box=1216,777,1317,834 size=700x395
2026-12-03 15:20:54 UTC  CROP  P11 P11_c01.jpg scan_box=1303,1312,1406,1367 size=700x374
2026-12-03 15:20:55 UTC  CROP  P13 P13_c01.jpg scan_box=673,1455,1203,1513 size=700x77
2026-12-03 15:20:55 UTC  CROP  P14 P14_c01.jpg scan_box=1218,1356,1450,1462 size=700x320
2026-12-03 15:20:56 UTC  CROP  P15 P15_c01.jpg scan_box=1442,1383,1665,1460 size=700x242
2026-12-03 15:20:56 UTC  CROP  P17 P17_c01.jpg scan_box=736,1697,1152,1780 size=700x140
2026-12-03 15:20:56 UTC  CROP  P19 P19_c01.jpg scan_box=658,1803,954,1888 size=700x201
2026-12-03 15:20:56 UTC  CROP  P19 P19_c02.jpg scan_box=981,1794,1476,1903 size=700x154
2026-12-03 15:20:57 UTC  CROP  P20 P20_c01.jpg scan_box=272,1933,485,2008 size=700x246
2026-12-03 15:20:57 UTC  CROP  P21 P21_c01.jpg scan_box=1023,1917,1320,1998 size=700x191
2026-12-03 15:20:57 UTC  CROP  P23 P23_c01.jpg scan_box=1161,1958,1357,2039 size=700x289
2026-12-03 15:20:58 UTC  CROP  P24 P24_c01.jpg scan_box=752,2134,1042,2225 size=700x220
2026-12-03 15:20:58 UTC  CROP  P27 P27_c01.jpg scan_box=1090,1510,1653,1711 size=700x250 on=G03
2026-12-03 15:20:59 UTC  CROP  P18 P18_c01.jpg scan_box=1206,1706,1336,1770 size=700x345
2026-12-03 15:22:25 UTC  READINGS  places=16 letters=31 seen_sha256=e824a5b1fe4534a1b23316e77ad67b2f93023250de0a931ece8af5d1b083c291
2026-12-03 15:24:43 UTC  APPLY  places=16 changed=8 page_sha256=1d05cd7179f9125b44c11341cb87d23b33569410d80435eaa3eb4077e183b4cd answers_sha256=f813439edf5befc77c105ec696dba6e541cbb4fef5c3291ea4339bc3edfce986 unknown_commands=0
2026-12-03 15:24:43 UTC  DONE  all conditions hold
```
