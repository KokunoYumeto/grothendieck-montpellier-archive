# How the run worked: Q21_02_21_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_02_21_014

Page: cote 21, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:12:20 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=39
2026-12-02 09:14:11 UTC  CROP  P01 P01_c01.jpg scan_box=1475,187,1574,244 size=700x403
2026-12-02 09:14:11 UTC  CROP  P02 P02_c01.jpg scan_box=234,250,339,296 size=700x307
2026-12-02 09:14:11 UTC  CROP  P04 P04_c01.jpg scan_box=1423,296,1485,343 size=700x531
2026-12-02 09:14:11 UTC  CROP  P07 P07_c01.jpg scan_box=697,457,861,514 size=700x243
2026-12-02 09:14:11 UTC  CROP  P10 P10_c01.jpg scan_box=1170,552,1276,607 size=700x363
2026-12-02 09:14:11 UTC  CROP  P20 P20_c01.jpg scan_box=695,945,751,1001 size=700x700
2026-12-02 09:14:12 UTC  CROP  P21 P21_c01.jpg scan_box=1153,940,1272,1013 size=700x429
2026-12-02 09:14:12 UTC  CROP  P22 P22_c01.jpg scan_box=1562,944,1671,1002 size=700x372
2026-12-02 09:14:12 UTC  CROP  P25 P25_c01.jpg scan_box=702,1171,886,1242 size=700x270
2026-12-02 09:14:12 UTC  CROP  P30 P30_c01.jpg scan_box=267,1485,366,1543 size=700x410
2026-12-02 09:14:12 UTC  CROP  P36 P36_c01.jpg scan_box=891,1655,1023,1724 size=700x366
2026-12-02 09:14:12 UTC  CROP  P36 P36_c02.jpg scan_box=1020,1641,1194,1716 size=700x302
2026-12-02 09:14:12 UTC  CROP  X01 X01_c01.jpg scan_box=1096,551,1172,609 size=700x534 on=G02
2026-12-02 09:14:13 UTC  CROP  X02 X02_c01.jpg scan_box=234,611,315,665 size=700x467 on=G02
2026-12-02 09:14:13 UTC  CROP  P12 P12_c01.jpg scan_box=840,611,985,670 size=700x285
2026-12-02 09:14:13 UTC  CROP  P16 P16_c01.jpg scan_box=798,768,964,816 size=700x202
2026-12-02 09:14:13 UTC  CROP  P38 P38_c01.jpg scan_box=1299,1923,1554,1972 size=700x135
2026-12-02 09:15:58 UTC  READINGS  places=13 letters=26 seen_sha256=b7efca1af04f7ae6bba2adf7cadc52a3e01bb0fd64215eb7a4d25cce4b928db1
2026-12-02 09:19:39 UTC  APPLY  places=13 changed=8 page_sha256=b868f69b0d74cd531033501fba205b962a8b58b0907eb7fdae23d00e51f0884d answers_sha256=835d32eb9de0cc9e6b43df34c2caff400469f9048eb4e0a8833e8df184963eac unknown_commands=0
2026-12-02 09:19:39 UTC  DONE  all conditions hold
2026-12-02 09:40:31 UTC  DONE  all conditions hold
```
