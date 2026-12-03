# How the run worked: Q156x6_11_156-6_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_11_156-6_086

Page: cote 156-6, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 14:31:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:25:19 UTC  PLACES  places=16 pictures=6 his=6 placed_by_map=34
2026-12-03 14:26:33 UTC  CROP  P03 P03_c01.jpg scan_box=1021,301,1629,383 size=700x94
2026-12-03 14:26:33 UTC  CROP  P05 P05_c01.jpg scan_box=738,393,925,468 size=700x281
2026-12-03 14:26:34 UTC  CROP  P08 P08_c01.jpg scan_box=1329,549,1422,637 size=700x662
2026-12-03 14:26:34 UTC  CROP  P09 P09_c01.jpg scan_box=944,720,1190,842 size=700x347
2026-12-03 14:26:34 UTC  CROP  P11 P11_c01.jpg scan_box=265,954,564,1043 size=700x208
2026-12-03 14:26:34 UTC  CROP  P16 P16_c01.jpg scan_box=720,1291,992,1520 size=700x589
2026-12-03 14:26:34 UTC  CROP  P19 P19_c01.jpg scan_box=636,1600,1308,1711 size=700x116
2026-12-03 14:26:34 UTC  CROP  P20 P20_c01.jpg scan_box=288,1749,539,1817 size=700x190 on=G05
2026-12-03 14:26:35 UTC  CROP  P24 P24_c01.jpg scan_box=1081,1885,1203,1960 size=700x430
2026-12-03 14:26:35 UTC  CROP  P25 P25_c01.jpg scan_box=1250,1884,1600,1949 size=700x130
2026-12-03 14:26:35 UTC  CROP  P27 P27_c01.jpg scan_box=700,1975,818,2070 size=700x564
2026-12-03 14:26:35 UTC  CROP  P34 P34_c01.jpg scan_box=594,2282,1152,2357 size=700x94
2026-12-03 14:26:35 UTC  CROP  P35 P35_c01.jpg scan_box=19,27,466,546 size=603x700 on=page.jpg
2026-12-03 14:26:35 UTC  CROP  P36 P36_c01.jpg scan_box=19,406,490,961 size=594x700 on=page.jpg
2026-12-03 14:26:36 UTC  CROP  P37 P37_c01.jpg scan_box=15,861,554,1476 size=613x700 on=page.jpg
2026-12-03 14:26:36 UTC  CROP  P38 P38_c01.jpg scan_box=15,1272,434,1930 size=446x700 on=page.jpg
2026-12-03 14:28:37 UTC  READINGS  places=16 letters=30 seen_sha256=b44fe0941c40459ea8f2a51ed7ef302d6c4db3ed929da381671d4d17069f95e9
2026-12-03 14:29:47 UTC  CROP  P34 P34_c02.jpg scan_box=390,2286,499,2345 size=700x379
2026-12-03 14:29:47 UTC  CROP  P37 P37_c02.jpg scan_box=259,937,582,1248 size=700x674 on=page.jpg
2026-12-03 14:29:47 UTC  CROP  X01 X01_c01.jpg scan_box=451,2075,609,2172 size=700x430 on=G05
2026-12-03 14:31:43 UTC  APPLY  places=16 changed=11 page_sha256=47bcbf7e243deab5b0e3451875620fec8bb512f5f14f2308513779db0e3a5e49 answers_sha256=7958ccd44cbdc702a3c1a0789d7879f4d7b7deac4c4183d9c0a8172ab72777d7 unknown_commands=0
2026-12-03 14:31:43 UTC  DONE  all conditions hold
```
