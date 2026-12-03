# How the run worked: Q156x9_08_156-9_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_08_156-9_041

Page: cote 156-9, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:03 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=17
2026-12-03 15:43:50 UTC  CROP  P01 P01_c01.jpg scan_box=238,106,361,194 size=700x501
2026-12-03 15:43:50 UTC  CROP  P03 P03_c01.jpg scan_box=944,267,1013,333 size=700x670
2026-12-03 15:43:50 UTC  CROP  P04 P04_c01.jpg scan_box=870,356,925,426 size=550x700
2026-12-03 15:43:50 UTC  CROP  P05 P05_c01.jpg scan_box=275,1112,611,1202 size=700x188
2026-12-03 15:43:51 UTC  CROP  P07 P07_c01.jpg scan_box=910,1179,1010,1261 size=700x574
2026-12-03 15:43:51 UTC  CROP  P08 P08_c01.jpg scan_box=1189,1272,1513,1376 size=700x225
2026-12-03 15:43:51 UTC  CROP  P09 P09_c01.jpg scan_box=599,1370,706,1470 size=700x654
2026-12-03 15:43:51 UTC  CROP  P10 P10_c01.jpg scan_box=814,1486,913,1600 size=608x700
2026-12-03 15:43:52 UTC  CROP  P10 P10_c02.jpg scan_box=951,1485,1042,1607 size=522x700
2026-12-03 15:43:52 UTC  CROP  P11 P11_c01.jpg scan_box=292,1705,729,1868 size=700x261
2026-12-03 15:43:52 UTC  CROP  P12 P12_c01.jpg scan_box=566,1914,788,2006 size=700x290
2026-12-03 15:43:52 UTC  CROP  P13 P13_c01.jpg scan_box=819,1902,1132,2004 size=700x228
2026-12-03 15:43:53 UTC  CROP  P14 P14_c01.jpg scan_box=579,2009,727,2103 size=700x445
2026-12-03 15:43:53 UTC  CROP  P14 P14_c02.jpg scan_box=765,1995,854,2081 size=700x676
2026-12-03 15:43:53 UTC  CROP  P15 P15_c01.jpg scan_box=1256,2003,1410,2097 size=700x427
2026-12-03 15:43:53 UTC  CROP  P16 P16_c01.jpg scan_box=623,2096,1000,2178 size=700x152
2026-12-03 15:43:54 UTC  CROP  P17 P17_c01.jpg scan_box=596,2186,764,2304 size=700x492
2026-12-03 15:43:55 UTC  CROP  P17 P17_c02.jpg scan_box=779,2165,1139,2283 size=700x229
2026-12-03 15:46:01 UTC  READINGS  places=16 letters=28 seen_sha256=a6e8643c1eeff412202193dbc11dd33105b90d5e4dedc908da7cf93594c6d1f3
2026-12-03 15:48:30 UTC  CROP  P05 P05_c02.jpg scan_box=316,1135,380,1182 size=700x514
2026-12-03 15:50:35 UTC  APPLY  places=16 changed=11 page_sha256=d336e880b3e57cd86d728a3eafdfd3795c5602e3ed817378a11c11ff653d43e5 answers_sha256=fe56306afb9e1967f77282c26b09758077b77f614c1d45e60761dcfe423f38b2 unknown_commands=0
2026-12-03 15:50:35 UTC  DONE  all conditions hold
2026-12-03 16:01:07 UTC  DONE  all conditions hold
```
