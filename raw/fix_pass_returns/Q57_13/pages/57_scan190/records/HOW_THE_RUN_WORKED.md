# How the run worked: Q57_13_57_190

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_13_57_190

Page: cote 57, scan 190. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:24 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=19
2026-12-03 15:20:14 UTC  CROP  P01 P01_c01.jpg scan_box=520,38,673,118 size=700x366
2026-12-03 15:20:15 UTC  CROP  P01 P01_c02.jpg scan_box=794,35,993,122 size=700x306
2026-12-03 15:20:16 UTC  CROP  P04 P04_c01.jpg scan_box=958,204,1026,289 size=560x700
2026-12-03 15:20:16 UTC  CROP  P05 P05_c01.jpg scan_box=251,347,362,424 size=700x486
2026-12-03 15:20:16 UTC  CROP  P06 P06_c01.jpg scan_box=800,321,1014,414 size=700x304
2026-12-03 15:20:17 UTC  CROP  P10 P10_c01.jpg scan_box=430,1013,905,1110 size=700x143
2026-12-03 15:20:17 UTC  CROP  P11 P11_c01.jpg scan_box=573,1122,943,1235 size=700x214
2026-12-03 15:20:17 UTC  CROP  P11 P11_c02.jpg scan_box=948,1083,1189,1254 size=700x497
2026-12-03 15:20:17 UTC  CROP  P14 P14_c01.jpg scan_box=645,1688,887,1770 size=700x237
2026-12-03 15:20:18 UTC  CROP  P15 P15_c01.jpg scan_box=710,1778,969,1860 size=700x222
2026-12-03 15:20:18 UTC  CROP  P15 P15_c02.jpg scan_box=1095,1746,1358,1837 size=700x242
2026-12-03 15:20:18 UTC  CROP  P16 P16_c01.jpg scan_box=1087,1856,1489,1926 size=700x122
2026-12-03 15:20:18 UTC  CROP  P18 P18_c01.jpg scan_box=1177,1906,1602,2003 size=700x160
2026-12-03 15:21:39 UTC  CROP  P11 P11_c03.jpg scan_box=1237,1108,1653,1306 size=700x333
2026-12-03 15:22:02 UTC  READINGS  places=11 letters=22 seen_sha256=c0472e9e1061339db1f3ad7d1db788be036550f0fb5f1c46c7855e67367ff493
2026-12-03 15:22:49 UTC  CROP  P02 P02_c01.jpg scan_box=1008,52,1112,110 size=700x390
2026-12-03 15:22:50 UTC  CROP  P02 P02_c02.jpg scan_box=247,124,333,170 size=700x374
2026-12-03 15:23:46 UTC  APPLY  places=11 changed=5 page_sha256=e70354d8d91fed09f9af9fa44058ab036535cf1ae00f943766f527b472db0d62 answers_sha256=c28eafef0b6c1b5d1d2eadb917aff07e3449d816bce8ce609da28523cb1ec57d unknown_commands=0
2026-12-03 15:23:46 UTC  DONE  all conditions hold
```
