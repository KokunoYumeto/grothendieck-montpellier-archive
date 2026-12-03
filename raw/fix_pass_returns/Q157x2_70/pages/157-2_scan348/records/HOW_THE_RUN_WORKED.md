# How the run worked: Q157x2_70_157-2_348

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_70_157-2_348

Page: cote 157-2, scan 348. Written by tools/done.py from out/progress.log, 2026-12-03 15:21:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:09 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=33
2026-12-03 15:18:51 UTC  CROP  P03 P03_c01.jpg scan_box=1505,258,1610,347 size=700x593
2026-12-03 15:18:51 UTC  CROP  P04 P04_c01.jpg scan_box=963,335,1195,400 size=700x196
2026-12-03 15:18:51 UTC  CROP  P05 P05_c01.jpg scan_box=1272,316,1517,393 size=700x220
2026-12-03 15:18:51 UTC  CROP  P06 P06_c01.jpg scan_box=546,477,755,546 size=700x231
2026-12-03 15:18:52 UTC  CROP  P06 P06_c02.jpg scan_box=1129,461,1440,532 size=700x160
2026-12-03 15:18:52 UTC  CROP  P11 P11_c01.jpg scan_box=1470,919,1617,989 size=700x333
2026-12-03 15:18:52 UTC  CROP  P14 P14_c01.jpg scan_box=1263,1009,1426,1106 size=700x417
2026-12-03 15:18:52 UTC  CROP  P15 P15_c01.jpg scan_box=254,1148,494,1229 size=700x236
2026-12-03 15:18:53 UTC  CROP  P18 P18_c01.jpg scan_box=928,1289,1270,1344 size=700x113
2026-12-03 15:18:53 UTC  CROP  P19 P19_c01.jpg scan_box=255,1392,382,1464 size=700x397
2026-12-03 15:18:53 UTC  CROP  P22 P22_c01.jpg scan_box=339,1620,423,1705 size=692x700
2026-12-03 15:18:53 UTC  CROP  P25 P25_c01.jpg scan_box=865,1732,1252,1806 size=700x134
2026-12-03 15:18:53 UTC  CROP  P26 P26_c01.jpg scan_box=1253,1811,1337,1875 size=700x533
2026-12-03 15:18:54 UTC  CROP  P33 P33_c01.jpg scan_box=542,2182,1187,2315 size=700x144
2026-12-03 15:18:54 UTC  CROP  P34 P34_c01.jpg scan_box=27,1399,152,1527 size=684x700
2026-12-03 15:19:49 UTC  READINGS  places=14 letters=14 seen_sha256=b0abab820408457791338f20ca959609e9ff9acdf3c83c4c40d7984df0bac7a3
2026-12-03 15:20:40 UTC  CROP  X01 X01_c01.jpg scan_box=340,1773,419,1827 size=700x478 on=G04
2026-12-03 15:21:30 UTC  APPLY  places=14 changed=10 page_sha256=5560f6c1f981c684a1f1debb35b47559a159b44c8a24b5d9273bdc90b98c7e18 answers_sha256=acbd6db7acd94a54d2202d5b21797f6b9aa4fcd2b7053547029fca628f1121f6 unknown_commands=0
2026-12-03 15:21:30 UTC  DONE  all conditions hold
```
